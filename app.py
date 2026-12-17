
from flask import Flask, render_template, jsonify, request
import chess
import requests
import json
import random
import os

app = Flask(__name__)

app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "0") == "1",
    )
if not app.config["SECRET_KEY"]:
        raise RuntimeError("Set the SECRET_KEY environment variable before starting ChessArenaX.")

from auth_payment import account_bp, init_account_db
from endgame_room import endgame_bp
from endgame_data import LESSONS as ENDGAME_LESSONS
from learning_progress import learning_bp, init_learning_db
from play_room import play_bp, init_play_db
from courses import courses_bp, course_lesson_keys
from completions import completions_bp, configure as configure_completions, init_completions_db
from move_explainer import describe_move, explain_opening_line

app.register_blueprint(account_bp)
app.register_blueprint(endgame_bp)
app.register_blueprint(learning_bp)
app.register_blueprint(play_bp)
app.register_blueprint(courses_bp)
app.register_blueprint(completions_bp)

init_account_db()
init_learning_db()
init_completions_db()
init_play_db()

# Opening library. Each opening has: slug, name, side, description and variations.
# Each variation has: name, plan and moves (SAN, from the standard start position).
# Every line is replayed with python-chess by tools/check_openings.py.

OPENINGS = [
    {
        "slug": "trompowsky",
        "name": "Trompowsky Attack",
        "side": "white",
        "description": "Challenge Black's knight early with Bg5 and build a flexible centre.",
        "variations": [
            {
                "name": "Main Line",
                "plan": "Develop actively, control the centre, and castle safely.",
                "moves": "d4 Nf6 Bg5 Ne4 Bf4 d5 e3 c5 Nd2 Nxd2 Qxd2 Nc6 Nf3 e6 c3 Bd6 Bb5 O-O O-O c4 Rfe1 Ne7 Ba4 a5 Bxd6 Qxd6 e4 dxe4 Rxe4 b6 Bc2 Bb7 Rh4 f5 Ne5 b5 Re1 Nc6 Rh3 Nxe5"
            },
            {
                "name": "Against ...d5",
                "plan": "Exchange the knight when useful and use your central space.",
                "moves": "d4 Nf6 Bg5 d5 Bxf6 exf6 e3 Bd6 c4 dxc4 Bxc4 O-O Nc3 Nd7 Qc2 f5 h4 Nf6 h5 g6 hxg6 hxg6 Nf3 Kg7 O-O-O c6 Qd2 Ne4 Qc2 b5 Bb3 Qe7 Rh4 a5 Rdh1 Nf6 Qd2"
            },
            {
                "name": "Flexible ...c5 Counterplay",
                "plan": "Meet White's central setup with ...c5, develop safely, and keep the position flexible.",
                "moves": "d4 Nf6 Bg5 Ne4 Bh4 c5 f3 Qa5+ c3 Nf6 Nd2 cxd4 Nb3 Qh5 Bf2 dxc3"
            }
        ]
    },
    {
        "slug": "kings-gambit",
        "name": "King's Gambit",
        "side": "white",
        "description": "Sacrifice the f-pawn for rapid development and attacking chances.",
        "variations": [
            {
                "name": "King's Gambit Accepted",
                "plan": "Develop quickly and challenge Black's kingside pawn chain.",
                "moves": "e4 e5 f4 exf4 Nf3 g5 h4 g4 Ne5 Nf6 d4 d6 Nd3 Nxe4 Bxf4 Bg7 Nc3 Nxc3 bxc3 O-O h5 c5 h6 Bf6 Be2 cxd4 O-O dxc3 Nf2 Nc6 Nxg4 Bxg4 Bxg4 Bd4+ Kh1 Qh4+ Bh3"
            },
            {
                "name": "Falkbeer Countergambit",
                "plan": "Open the centre carefully and avoid falling behind in development.",
                "moves": "e4 e5 f4 d5 exd5 e4 d3 Nf6 dxe4 Nxe4 Nf3 Bc5 Qe2 Bf5 Nc3 Qe7 Be3 Nxc3 Bxc5 Qxe2+ Bxe2 Nxe2 Kxe2 Nd7 Bd4 O-O-O Rac1 Rhe8+ Kf2 Re4"
            },
            {
                "name": "Classical Declined Setup",
                "plan": "If Black declines the pawn, develop rapidly, keep the centre under pressure, and castle before launching an attack.",
                "moves": "e4 e5 f4 Bc5 Nf3 d6 Nc3 Nf6 Bc4 Nc6 d3 O-O Qe2 Bg4"
            }
        ]
    },
    {
        "slug": "danish-gambit",
        "name": "Danish Gambit",
        "side": "white",
        "description": "Offer pawns for open diagonals and quick attacking development.",
        "variations": [
            {
                "name": "Accepted Gambit",
                "plan": "Use your bishops and rapid development to compensate for the pawns.",
                "moves": "e4 e5 d4 exd4 c3 dxc3 Bc4 cxb2 Bxb2 Nf6 Nc3 Bb4 Qb3 Bxc3+ Qxc3 d6 Nf3 Nc6 O-O O-O Rae1 Be6 Bxe6 fxe6 Qb3 Qd7 Bxf6 Rxf6 e5 Rxf3 Qxf3 d5 Qe3 Ne7 f4 d4 Qb3 Qd5 g4 Qxb3 axb3 Nd5 Kf2 c5 Ke2 b6 Kd3 a5 Ke4 Nb4 Rc1 d3 f5 Kf7"
            },
            {
                "name": "Declined with ...d5",
                "plan": "Keep the centre active and develop your pieces naturally.",
                "moves": "e4 e5 d4 exd4 c3 d5 exd5 Qxd5 cxd4 Nc6 Nf3 Bg4 Be2 Bb4+ Nc3 Bxf3 Bxf3 Qc4 Qb3 Qxb3 axb3 Nge7 O-O O-O-O Be3 a6 Ra4 a5 Rd1 Rhe8 g3 Nf5 Bg4 g6 Na2"
            },
            {
                "name": "Danish Gambit Declined",
                "plan": "If Black holds the centre, use c3 and d4 to challenge it, then develop without forcing the sacrifice.",
                "moves": "e4 e5 d4 exd4 c3 d5 exd5 Qxd5 cxd4 Nc6 Nf3 Bg4 Nc3 Bb4 Be2 Bxf3 Bxf3 Qc4 Qb3 Qxb3 axb3 Nge7 O-O O-O-O Be3 a6 Ra4 a5 Rd1 Rhe8 g3 Nf5 Bg4 g6 d5 Ne5 Bxf5+ gxf5"
            }
        ]
    },
    {
        "slug": "italian-game",
        "name": "Italian Game",
        "side": "white",
        "description": "Develop naturally, castle, and apply pressure near Black's f7-square.",
        "variations": [
            {
                "name": "Giuoco Piano",
                "plan": "Prepare d4 with support from your pieces.",
                "moves": "e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d3 d6 O-O O-O b4 Bb6 a4 a6 Nbd2 h6 h3 Be6 Re1 Ba7 Bxe6 fxe6 Nf1 Qe8 Ra2 Rd8 N1h2 Bb6 Qb3 Nh5 a5 Ba7 Kh1 Qd7"
            },
            {
                "name": "Two Knights Defence",
                "plan": "Develop quickly and contest the centre.",
                "moves": "e4 e5 Nf3 Nc6 Bc4 Nf6 d3 Bc5 O-O d6 c3 O-O b4 Bb6 a4 a6 h3 h6 Nbd2 Ba7 Re1 Be6 Bxe6 fxe6 Ra2 Qd7 Nf1 Qe8 N1h2 Ne7 Qb3 Qf7 Rc2 Nc6 Kh1 Ne7"
            },
            {
                "name": "Evans Gambit",
                "plan": "Gain tempi by offering the b-pawn, then use c3 and d4 to build a strong centre and open lines.",
                "moves": "e4 e5 Nf3 Nc6 Bc4 Bc5 b4 Bxb4 c3 Ba5 d4 exd4 O-O Nf6 e5 d5 exf6 dxc4 Re1+ Be6 fxg7 Rg8 Bg5 Qd5 Nbd2 Rxg7 Ne4 Rg6 Nh4 Rxg5 Nf6+ Kd8 Nxd5 Rxd5 cxd4 Bxe1 Qxe1 Kd7 Nf3 Rd8 Qc3 Rd6 h3 Kc8 Kh2"
            }
        ]
    },
    {
        "slug": "london-system",
        "name": "London System",
        "side": "white",
        "description": "Build a dependable setup with d4, Bf4, e3, and Nf3.",
        "variations": [
            {
                "name": "Classic Setup",
                "plan": "Complete development before choosing a central or kingside plan.",
                "moves": "d4 d5 Bf4 Nf6 e3 e6 Nf3 Bd6 Bg3 O-O Bd3 c5 c3 Qc7 Nbd2 Nbd7 Bxd6 Qxd6 O-O b6 Qe2 Bb7 Rfd1 Rfd8 a4 Qc7 h3 h6 Nf1 a6 Bc2 Re8 N3h2 a5 Ng4 Ba6"
            },
            {
                "name": "Against ...g6",
                "plan": "Keep the bishop active and build a solid pawn centre.",
                "moves": "d4 Nf6 Bf4 g6 e3 Bg7 Nf3 O-O Be2 d6 O-O c5 Nbd2 Nc6 c3 Nh5 d5 Nxf4 exf4 Nb8 Re1 Nd7 a4 Nf6 Nc4 Rb8 h4 Qc7 g3 b6 Ne3 a6 Nd2 b5 h5"
            },
            {
                "name": "London vs King's Fianchetto",
                "plan": "Develop behind a stable pawn structure, then challenge Black's centre with c3 and keep the dark-squared bishop active.",
                "moves": "d4 Nf6 Bf4 g6 e3 Bg7 h3 O-O Nf3 d6 Be2 c5 c3 Qb6 Qc1 cxd4 exd4 e5 dxe5 Nd5 Bh2 dxe5 O-O Nc6 Nbd2 Qc7 Re1 Nf4 Bxf4 exf4 Bc4 Bd7 Bd3 Rad8 Qc2 Ne5 Be4"
            }
        ]
    },
    {
        "slug": "ruy-lopez",
        "name": "Ruy Lopez",
        "side": "white",
        "description": "Put long-term pressure on Black's knight and develop harmoniously.",
        "variations": [
            {
                "name": "Morphy Defence",
                "plan": "Castle, develop the rook, and prepare to challenge the centre.",
                "moves": "e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Be7 Re1 b5 Bb3 d6 c3 Na5 Bc2 c5 h3 O-O d4 Qc7 d5 Nc4 b3 Nb6 a4 c4 axb5 cxb3 Bd3 Nfd7 Qxb3 Nc5 Qc2 Nxd3 Qxd3 f5 Nbd2 Qb7 Ba3 axb5 Qxb5 fxe4 Nxe4 Nxd5 Qxb7"
            },
            {
                "name": "Exchange Variation",
                "plan": "Trade bishop for knight and aim to use the resulting pawn structure.",
                "moves": "e4 e5 Nf3 Nc6 Bb5 a6 Bxc6 dxc6 O-O f6 d4 exd4 Nxd4 c5 Nb3 Qxd1 Rxd1 Bd7 Bf4 O-O-O Nc3 Be6 Rxd8+ Kxd8 Rd1+ Kc8 a4 Bxb3 cxb3 Ne7 h4 Nc6 Kf1 Be7 Nd5"
            },
            {
                "name": "Open Ruy Lopez",
                "plan": "After ...Nxe4, use d4 to gain central space and develop with tempo while Black's knight is exposed.",
                "moves": "e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Nxe4 d4 Nd6 Bxc6 dxc6 dxe5 Nf5 Qxd8+ Kxd8 Nc3 Ke8 h3 Be6 g4 Ne7 Nd4 Bd7 f4 Nd5 Nxd5 cxd5 f5 c5 Nf3 Bc6 Bf4 d4 Rae1 Rd8 Kh2"
            }
        ]
    },
    {
        "slug": "queens-gambit",
        "name": "Queen's Gambit",
        "side": "white",
        "description": "Challenge Black's d-pawn and fight for central control.",
        "variations": [
            {
                "name": "Queen's Gambit Declined",
                "plan": "Develop behind a stable centre and prepare pressure against d5.",
                "moves": "d4 d5 c4 e6 Nc3 Nf6 Bg5 Be7 e3 O-O Nf3 b6 cxd5 Nxd5 Nxd5 exd5 Bxe7 Qxe7 Rc1 Bb7 Bd3 g6 O-O c5 b3 Nd7 Qd2 Rfc8 Qb2 a5 Bb5 Bc6 Bxc6 Rxc6 Rfd1"
            },
            {
                "name": "Queen's Gambit Accepted",
                "plan": "Use development and central control as compensation for the c-pawn.",
                "moves": "d4 d5 c4 dxc4 e3 Nf6 Bxc4 e6 Nf3 c5 O-O a6 dxc5 Qxd1 Rxd1 Bxc5 Be2 b6 Nd4 Bb7 Nc3 Nbd7 a3 Rc8 Bd2 g5 b4 Bd6 Rac1 Ke7 Be1 Rhd8 b5 a5 Nc6+"
            },
            {
                "name": "Slav Defence",
                "plan": "Support the d-pawn with ...c6, develop the queenside, and avoid weakening the centre unnecessarily.",
                "moves": "d4 d5 c4 c6 Nf3 Nf6 Nc3 e6 Bg5 Be7 e3 O-O a3 Nbd7 Qc2 b6 cxd5 cxd5 Bd3 Bb7 h3 Rc8 Qb3 Ne4 Bxe7 Qxe7 Ne2 Nd6 O-O Nb8 Rfc1 h6 Qd1 Nc4 Rab1 Ba6"
            }
        ]
    },
    {
        "slug": "vienna-game",
        "name": "Vienna Game",
        "side": "white",
        "description": "A flexible opening with both positional and attacking possibilities.",
        "variations": [
            {
                "name": "Vienna Game",
                "plan": "Develop the bishop and prepare a central advance.",
                "moves": "e4 e5 Nc3 Nf6 g3 d5 exd5 Nxd5 Bg2 Be6 Nf3 Nc6 O-O Nxc3 bxc3 e4 Ne1 f5 d3 Qd7 Qe2 O-O-O dxe4 fxe4 Bxe4 Re8 Qd3 Bc5 Bf4 Bg4 Qc4 Bb6 Nd3 Na5 Qb4"
            },
            {
                "name": "Vienna Gambit",
                "plan": "Use f4 to challenge Black's centre and open attacking lines.",
                "moves": "e4 e5 Nc3 Nf6 f4 d5 fxe5 Nxe4 Nf3 Be7 d3 Nxc3 bxc3 O-O Be2 f6 exf6 Bxf6 d4 Bh4+ g3 Be7 O-O Bh3 Re1 Nc6 Bf1 Bxf1 Rxf1 Na5 Qe2 Qe8 Bf4 Bd6 Be5"
            },
            {
                "name": "Vienna Gambit Accepted",
                "plan": "Use f4 to challenge e5, then build a centre and develop quickly if Black accepts the pawn.",
                "moves": "e4 e5 Nc3 Nc6 f4 exf4 Nf3 g5 d4 g4 Bxf4 gxf3"
            }
        ]
    },
    {
        "slug": "reti-opening",
        "name": "Réti Opening",
        "side": "white",
        "description": "Control the centre from the flanks before striking with central pawns.",
        "variations": [
            {
                "name": "King's Indian Attack Setup",
                "plan": "Fianchetto your bishop and keep the centre flexible.",
                "moves": "Nf3 d5 c4 e6 g3 Nf6 Bg2 Be7 O-O O-O d3 c5 cxd5 exd5 d4 c4 Nc3 h6 Ne5 Nc6 b3 cxb3 Nxc6 bxc6 axb3 Bb4 Na4 Qe7 Bd2 Bd6 Nb6 Rb8 Nxc8 Rfxc8 Bf3"
            },
            {
                "name": "Symmetrical Réti",
                "plan": "Develop naturally and prepare a timely central break.",
                "moves": "Nf3 Nf6 c4 c5 g3 g6 Bg2 Bg7 O-O O-O Nc3 d5 cxd5 Nxd5 d4 Nxc3 bxc3 Be6 dxc5 Nc6 Qc2 Qa5 Rb1 Qxa2 Qxa2 Bxa2 Rxb7 Bd5 Nd4 Nxd4 Bxd5 Nxe2+ Kg2 e6 Bf3"
            },
            {
                "name": "Réti: Space-Gaining Line",
                "plan": "Use the flank pawns to gain space while keeping central options flexible; meet ...d4 by challenging it.",
                "moves": "Nf3 d5 c4 d4 b4 c5 e3 Nf6 exd4 cxd4 Bb2 e5 c5 Nc6 Bb5 Bg4 h3 Bxf3 Qxf3 Qd5 Qxd5 Nxd5 a3 a5 Bc4 O-O-O b5 Na7 a4 Bxc5 Ba3 Nb4 d3 Nc2+ Kd1"
            }
        ]
    },
    {
        "slug": "four-knights",
        "name": "Four Knights Game",
        "side": "white",
        "description": "Develop both knights and contest the centre using classical principles.",
        "variations": [
            {
                "name": "Spanish Four Knights",
                "plan": "Develop with tempo and prepare to castle.",
                "moves": "e4 e5 Nf3 Nc6 Nc3 Nf6 Bb5 Bb4 O-O O-O d3 Bxc3 bxc3 d6 Bg5 Ne7 Bxf6 gxf6 Nh4 c6 Ba4 d5 Bb3 a5 a4 dxe4 dxe4 Qxd1 Rfxd1 Kg7 f3 Ng6 Nxg6 hxg6 Rd6"
            },
            {
                "name": "Scotch Four Knights",
                "plan": "Open the centre when your development supports active play.",
                "moves": "e4 e5 Nf3 Nc6 Nc3 Nf6 d4 exd4 Nxd4 Bb4 Nxc6 bxc6 Bd3 O-O O-O d5 exd5 cxd5 Qf3 c6 h3 a5 Na4 Re8 Rd1 Be6 Bf4 Nd7 c4 Qf6 cxd5 Bxd5 Qg4 Nc5"
            },
            {
                "name": "Scotch Four Knights: Exchange",
                "plan": "Open the centre with d4, recapture with a piece, and decide whether to exchange or maintain central tension.",
                "moves": "e4 e5 Nf3 Nc6 Nc3 Nf6 d4 exd4 Nxd4 Bb4 Nxc6 bxc6 Bd3 d5 exd5 O-O O-O cxd5 Bg5 c6 Qf3 Bd6 h3 h6 Bh4 Be5 Rae1 Qd6 Na4 Bd7 a3 a5 Nb6 Rae8 Rxe5 Rxe5"
            }
        ]
    },
    {
        "slug": "sicilian-defense",
        "name": "Sicilian Defense",
        "side": "black",
        "description": "Answer 1.e4 with ...c5 and fight for the centre asymmetrically.",
        "variations": [
            {
                "name": "Open Sicilian: ...d6",
                "plan": "Challenge White's centre and prepare queenside counterplay.",
                "moves": "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6 Be3 e6 Qd2 b5 f3 h5 Be2 Be7 a4 b4 Na2 e5 Nb3 a5 Bb5+ Bd7 c4 O-O Nac1 Na6 Nd3 Nc7 Bb6 Qb8 Bxa5 Nxb5"
            },
            {
                "name": "Classical Setup",
                "plan": "Develop actively and prepare central counterplay.",
                "moves": "e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 d6 Be2 e6 Be3 Be7 Qd2 e5 Nb3 Ng4 Bxg4 Bxg4 f3 Be6 Nd5 Bxd5 Qxd5 O-O O-O Bg5 Bxg5 Qxg5 Rf2 Rfd8 f4 Qe7 f5 Qf6"
            },
            {
                "name": "Dragon Setup",
                "plan": "Fianchetto the bishop, castle, and use the semi-open c-file plus central breaks for counterplay.",
                "moves": "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 g6 Be3 Bg7 f3 O-O Qd2 Nc6 g4 Be6 Nxe6 fxe6 O-O-O Ne5 Be2 Qc8 h4 Nfd7 h5 Nc4 Bxc4 Qxc4 hxg6 hxg6 f4 Bxc3 bxc3 Rac8 Qh2 Kf7"
            }
        ]
    },
    {
        "slug": "caro-kann",
        "name": "Caro-Kann Defense",
        "side": "black",
        "description": "Support ...d5 with ...c6 and aim for a sound pawn structure.",
        "variations": [
            {
                "name": "Classical Variation",
                "plan": "Develop the light-squared bishop before playing ...e6.",
                "moves": "e4 c6 d4 d5 Nc3 dxe4 Nxe4 Bf5 Ng3 Bg6 Nf3 Nf6 Bd3 e6 Bxg6 hxg6 Qe2 Nbd7 c3 Bd6 O-O O-O Bg5 Qc7 Rfe1 c5 Rad1 Rfe8 Ne4 Nxe4 Qxe4 Nf6 Qh4 Be7 dxc5"
            },
            {
                "name": "Advance Variation",
                "plan": "Attack White's pawn chain with ...c5.",
                "moves": "e4 c6 d4 d5 e5 Bf5 Nf3 e6 Be2 c5 O-O Nc6 c3 a6 Be3 Qb6 Nh4 Be4 Nd2 Be7 Nhf3 Bg6 c4 cxd4 cxd5 dxe3 Nc4 exf2+ Rxf2 Qc5 dxc6 Rd8 Qb3 Nh6 cxb7"
            },
            {
                "name": "Advance Variation: ...c5",
                "plan": "Challenge White's space with ...c5 while developing pieces and keeping the king safe.",
                "moves": "e4 c6 d4 d5 e5 Bf5 Nc3 e6 g4 Bg6 Nge2 c5 h4 cxd4 Nxd4 h5 Bg5 Qb6 Be3 Nd7 Bb5 a6 Bxd7+ Kxd7 Nxe6 Qxe6 Nxd5 Rd8 Nf4+ Ke8 Qxd8+ Kxd8 Nxe6+ fxe6 Bb6+ Ke7"
            }
        ]
    },
    {
        "slug": "scandinavian-defense",
        "name": "Scandinavian Defense",
        "side": "black",
        "description": "Challenge White's e-pawn immediately with ...d5.",
        "variations": [
            {
                "name": "Main Line: ...Qxd5",
                "plan": "Recover the pawn and develop while avoiding unnecessary queen moves.",
                "moves": "e4 d5 exd5 Qxd5 Nc3 Qa5 d4 Nf6 Nf3 c6 Bd2 Bf5 Bc4 e6 Nd5 Qd8 Nxf6+ Qxf6 Qe2 Nd7 O-O-O Bg4 d5 Bxf3 gxf3 Ba3 c3 cxd5"
            },
            {
                "name": "Modern ...Nf6",
                "plan": "Develop a piece first and recapture the pawn with a piece.",
                "moves": "e4 d5 exd5 Nf6 d4 Nxd5 Nf3 g6 Be2 Bg7 O-O Nc6 c4 Nf6 d5"
            },
            {
                "name": "Modern Queen Retreat",
                "plan": "Retreat the queen to a useful square, then develop normally and prepare ...c6 or ...e6.",
                "moves": "e4 d5 exd5 Qxd5 Nc3 Qd6 d4 Nf6 Nf3 c6 Bc4 Bf5 Ne5 Be6 Bxe6"
            }
        ]
    },
    {
        "slug": "pirc-defense",
        "name": "Pirc Defense",
        "side": "black",
        "description": "Allow White a broad centre, then attack it with pieces and pawn breaks.",
        "variations": [
            {
                "name": "Classical System",
                "plan": "Fianchetto the bishop and pressure White's central pawns.",
                "moves": "e4 d6 d4 Nf6 Nc3 g6 Nf3 Bg7 Be2 O-O O-O Bg4 a4 e5 d5 a5 Bg5 Na6 Nd2 Bxe2 Qxe2 Qd7 Nc4 b6 g3 Nh5 Rae1 Nc5 b3 f5 f3 Nf6 Bc1 h5 Qg2"
            },
            {
                "name": "Austrian Attack",
                "plan": "Challenge White's centre with a timely ...c5 or ...e5.",
                "moves": "e4 d6 d4 Nf6 Nc3 g6 f4 Bg7 Nf3 O-O Bd3 Nc6 e5 Nh5 O-O dxe5 dxe5 f6 exf6 Nxf6 Bc4+ Kh8 Qxd8 Nxd8 Re1 c5 h3 Nc6 Be3 Nh5 Ne5 Nd4 Bxd4 cxd4 Ne2"
            },
            {
                "name": "Austrian Attack: Central Counter",
                "plan": "Allow White a broad centre, then undermine it with ...c5 and ...e6 rather than passively defending.",
                "moves": "e4 d6 d4 Nf6 Nc3 g6 f4 Bg7 Nf3 O-O Bd3 c5 d5 e6 dxe6 fxe6 a4 Nc6 O-O a6 Bc4 Nxe4 Nxe4 d5 f5 gxf5 Bg5 Qc7 Bxd5 Nb4 Nc3 exd5 Nxd5 Nxd5 Qxd5+ Qf7 Qxc5 Bd7"
            }
        ]
    },
    {
        "slug": "modern-defense",
        "name": "Modern Defense",
        "side": "black",
        "description": "Fianchetto the bishop and keep the central pawn structure flexible.",
        "variations": [
            {
                "name": "Robatsch Setup",
                "plan": "Invite White forward, then attack the centre.",
                "moves": "e4 g6 d4 Bg7 Nc3 d6 Nf3 a6 Be2 b5 O-O e6 a4 b4 Na2 Nf6 e5 Nd5 Bg5 Qd7 c4 bxc3 Nxc3 Bb7 Qb3 Bc6 Ne4"
            },
            {
                "name": "Against 1.d4",
                "plan": "Develop the bishop and prepare a later central counterstrike.",
                "moves": "d4 g6 c4 Bg7 Nc3 d6 e4 Nc6 Be3 e5 d5 Nce7 c5 Nf6 Bb5+ Nd7 cxd6 cxd6 f3 f5 Nh3 O-O a4 Nf6 Nf2 f4 Bd2 g5 Be2 h5 Qb3 Ng6 O-O-O"
            },
            {
                "name": "Modern: Queenside Expansion",
                "plan": "Fianchetto first, then use ...a6 and ...b5 for queenside space while retaining central flexibility.",
                "moves": "e4 g6 d4 Bg7 Nc3 d6 Be3 a6 Qd2 b5 O-O-O Nd7 h4 h5 Nh3 c6 Ng5 Qa5 Kb1 Nh6 f3 Rb8 Qe1 Nb6 e5 Nd5 Bd2"
            }
        ]
    },
    {
        "slug": "kings-indian-defense",
        "name": "King's Indian Defense",
        "side": "black",
        "description": "Fianchetto the bishop and counterattack White's centre.",
        "variations": [
            {
                "name": "Classical Setup",
                "plan": "Finish development and prepare the central break ...e5.",
                "moves": "d4 Nf6 c4 g6 Nc3 Bg7 e4 d6 Nf3 O-O Be2 e5 d5 a5 h3 Na6 g4 Nd7 Bg5 f6 Be3 Ndc5 Qd2 f5 Bg5 Bf6 gxf5 gxf5 Bh6 fxe4 Ng5 Bf5 Rg1 Kh8 O-O-O Qe7"
            },
            {
                "name": "Fianchetto Variation",
                "plan": "Develop harmoniously and maintain pressure on the centre.",
                "moves": "d4 Nf6 c4 g6 Nf3 Bg7 g3 O-O Bg2 d6 O-O c6 Nc3 d5 cxd5 cxd5 Bf4 Nc6 Ne5 Bf5 Nxc6 bxc6 Rc1 Rc8 b3 h5 Qd2 h4 gxh4 Nh5 Bg3 Re8 e3 e6 Bf3"
            },
            {
                "name": "Sämisch-Style Centre",
                "plan": "Complete development and use ...e5 to challenge the centre; after d5, seek queenside counterplay.",
                "moves": "d4 Nf6 c4 g6 Nc3 Bg7 e4 d6 f3 O-O Be3 e5 d5 Nfd7 h4 f5 g4 Nf6 exf5 gxf5 h5 fxg4 h6 Bh8 Be2 g3 Qd2 Bf5 O-O-O Na6 Qe1"
            }
        ]
    },
    {
        "slug": "queens-indian-defense",
        "name": "Queen's Indian Defense",
        "side": "black",
        "description": "Use ...b6 and ...Bb7 to control central squares from a distance.",
        "variations": [
            {
                "name": "Classical Setup",
                "plan": "Fianchetto the queen's bishop and contest the centre.",
                "moves": "d4 Nf6 c4 e6 Nf3 b6 g3 Bb7 Bg2 Be7 O-O O-O d5 exd5 Nh4 c6 cxd5 Nxd5 Nf5 Nc7 Nc3 d5 e4 Bf6 exd5 Nxd5 Nxd5 cxd5 Bf4 Nc6 Bxd5 Na5 Bxb7 Qxd1 Raxd1 Nxb7"
            },
            {
                "name": "Petrosian-Style Setup",
                "plan": "Keep the centre stable and use piece pressure to restrict White.",
                "moves": "d4 Nf6 c4 e6 Nf3 b6 a3 Bb7 Nc3 d5 cxd5 Nxd5 Bd2 Be7 Qa4+ Nd7 Nxd5 exd5 Ne5 Bd6 Nxd7 Qxd7 Qxd7+ Kxd7 h4 a5 Rh3 f5 Rc3 Rhe8 g3 c5 dxc5 bxc5 Rac1 c4"
            },
            {
                "name": "Queen's Indian: ...Ne4",
                "plan": "Use the fianchettoed bishop to influence the centre and place a knight actively on e4 when possible.",
                "moves": "d4 Nf6 c4 e6 Nf3 b6 g3 Bb7 Bg2 Be7 O-O O-O Nc3 Ne4 Bd2 d6 Qc2 Nxd2 Nxd2 Bxg2 Kxg2 Nd7 Qd3 c6 a4 Bf6 e3 Rc8 Rad1 Re8 b4 a5 b5 c5 Rfe1 Qc7 Rc1 cxd4"
            }
        ]
    },
    {
        "slug": "dutch-defense",
        "name": "Dutch Defense",
        "side": "black",
        "description": "Play ...f5 to control e4 and create kingside attacking chances.",
        "variations": [
            {
                "name": "Classical Dutch",
                "plan": "Support your kingside space and complete development.",
                "moves": "d4 f5 c4 Nf6 g3 e6 Bg2 Be7 Nf3 O-O O-O c6 Nc3 d5 Qc2 dxc4 Re1 Nbd7 a3 Nb6 e4 fxe4 Nxe4 Nxe4 Rxe4 e5 Rxe5 Bg4 Bg5 Bf6 Bxf6 gxf6 Ree1 Qd7 Qc3"
            },
            {
                "name": "Leningrad Setup",
                "plan": "Fianchetto the bishop and combine kingside space with central play.",
                "moves": "d4 f5 c4 Nf6 g3 g6 Bg2 Bg7 Nf3 O-O O-O d6 Nc3 c6 b4 e5 dxe5 dxe5 e4 Qxd1 Rxd1 Re8 Rb1 Be6 c5 Nbd7 Ng5 Bc4 exf5 gxf5 Bh3 Nd5 Nxd5 cxd5 Bxf5"
            },
            {
                "name": "Dutch: Classical Setup",
                "plan": "Control e4 with ...f5, finish development, and prepare a central or kingside pawn break.",
                "moves": "d4 f5 g3 Nf6 Bg2 e6 Nf3 Be7 O-O O-O c4 d6 Nc3 Ne4 Nxe4 fxe4 Nd2 d5 f3 Nc6 cxd5 exf3 Nxf3 exd5 Bf4 a5 Qa4 Ra6 h4 Rb6 Ne5 Nxe5 Bxe5 Rxf1+ Rxf1 c6 Qc2"
            }
        ]
    },
    {
        "slug": "english-symmetrical-defense",
        "name": "English Defense — Symmetrical Variation",
        "side": "black",
        "description": "Meet 1.c4 with ...c5 and mirror White's flank-pawn strategy.",
        "variations": [
            {
                "name": "Symmetrical English",
                "plan": "Develop both knights and keep control of central squares.",
                "moves": "c4 c5 Nc3 Nc6 g3 g6 Bg2 Bg7 Nf3 Nf6 O-O O-O d4 d6 h3 cxd4 Nxd4 Nxd4 Qxd4 Be6 Qh4 Rc8 b3 d5 Rd1 Qa5 cxd5 Nxd5 Bxd5 Qxc3 Bd2 Qe5 Bf3 Rfd8 Be3 Qa5"
            },
            {
                "name": "Four Knights Setup",
                "plan": "Develop before deciding on a central pawn break.",
                "moves": "c4 c5 Nf3 Nf6 Nc3 Nc6 g3 g6 Bg2 Bg7 O-O O-O d4 d6 d5 Na5 Nd2 Rb8 Rb1 a6 b3 b5 Bb2 bxc4 bxc4 Bh6 Ba1 Rb4 Rxb4 cxb4 Nce4 Nxe4 Nxe4 Nb7 Qd4"
            },
            {
                "name": "Symmetrical English: ...d5 Break",
                "plan": "Mirror White's flank setup, develop efficiently, and look for a timely central break rather than passively copying.",
                "moves": "c4 c5 Nc3 Nc6 g3 g6 Bg2 Bg7 Nf3 Nf6 O-O O-O d3 d6 Rb1 a6 b3 Bd7 Bb2 b5 d4 bxc4 dxc5 cxb3 axb3 dxc5 Na4 Nb4 Nxc5 Bc6 Qxd8 Raxd8 Rfc1 Na2 Rc2 Nb4 Rc4"
            }
        ]
    },
    {
        "slug": "budapest-defense",
        "name": "Budapest Gambit",
        "side": "black",
        "description": "Respond to 1.d4 and 2.c4 with ...e5, offering a pawn for active play.",
        "variations": [
            {
                "name": "Main Line: ...Ng4",
                "plan": "Use active piece development to compensate for the pawn.",
                "moves": "d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 d6 Bg5 Qd7 exd6 h6 Bh4 g5 Bg3 Bxd6 Qb3 Bxg3 hxg3 Qe7 Qc3 Rf8 e3 Bf5 Bd3 Bd7 Rb1 O-O-O b4 Nxe3 fxe3"
            },
            {
                "name": "Early ...Bb4+",
                "plan": "Use the check to disrupt White's development and create active play.",
                "moves": "d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Bb4+ Bd2 Nc6 Bxb4"
            },
            {
                "name": "Budapest: Main Development",
                "plan": "After sacrificing the e-pawn, develop with tempo and use active pieces to compensate for the pawn.",
                "moves": "d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 Qe7 a3 Ngxe5 Nxe5 Nxe5 e3 Bxd2+ Qxd2 d6 Be2 b6 Qd5 Rb8 Qd4 O-O O-O h6 b4 Re8 Rfe1 a5 Bg3 Ra8 Qe4 Rb8"
            }
        ]
    }
]


# -------------------------
# Opening Trainer functions
# -------------------------

# Engine comments per opening move, made by tools that check every line with Stockfish.
# If the file is missing, the explanations still work without the engine sentence.
OPENING_ENGINE_NOTES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "opening_engine_notes.json")
try:
    with open(OPENING_ENGINE_NOTES_FILE, encoding="utf-8") as _notes_file:
        OPENING_ENGINE_NOTES = json.load(_notes_file)
except (OSError, ValueError):
    OPENING_ENGINE_NOTES = {}

from completions import configure_courses
configure_courses(course_lesson_keys())
configure_completions(
    len(ENDGAME_LESSONS),
    [f"opening:{op['slug']}:{i}" for op in OPENINGS for i in range(len(op["variations"]))],
)


@app.route("/")
def home():
    white_openings = [o for o in OPENINGS if o.get("side", "").lower() == "white"]
    black_openings = [o for o in OPENINGS if o.get("side", "").lower() == "black"]

    return render_template(
        "index.html",
        white_openings=white_openings,
        black_openings=black_openings,
        opening_count=len(OPENINGS),
        variation_count=sum(len(o.get("variations", [])) for o in OPENINGS),
        endgame_count=len(ENDGAME_LESSONS)
    )

@app.route("/privacy")
def privacy_policy():
    return render_template("privacy.html")

@app.route("/openings")
def openings_home():
    white_openings = [
        o for o in OPENINGS
        if o.get("side", "").lower() == "white"
    ]
    black_openings = [
        o for o in OPENINGS
        if o.get("side", "").lower() == "black"
    ]

    return render_template(
        "openings.html",
        white_openings=white_openings,
        black_openings=black_openings
    )


@app.route("/opening/<slug>")
def opening_page(slug):
    opening = next((o for o in OPENINGS if o["slug"] == slug), None)

    if opening is None:
        return "Opening not found", 404

    explained_variations = []

    for index, variation in enumerate(opening.get("variations", [])):
        moves = variation.get("moves", [])
        if isinstance(moves, str):
            moves = moves.split()
        engine_rows = OPENING_ENGINE_NOTES.get(opening["slug"], {}).get(str(index))
        try:
            explained_moves = [
                {"san": item["san"], "explanation": item["explanation"]}
                for item in explain_opening_line(moves, engine_rows)
            ]
        except ValueError:
            # Unreachable for the bundled library, which is validated in tests.
            explained_moves = [{"san": san, "explanation": "This move could not be explained."}
                               for san in moves]

        explained_variations.append({
            **variation,
            # The browser trainer expects an array of SAN moves, not one string.
            "moves": moves,
            "explained_moves": explained_moves
        })

    # opening.html reads its lines from opening.variations, so include
    # the enriched variations here to restore the move-by-move explanations.
    opening_for_template = {
        **opening,
        "variations": explained_variations
    }

    return render_template(
        "opening.html",
        opening=opening_for_template
    )


# -------------------------
# Tactics Trainer functions
# -------------------------

PUZZLE_URL = (
    "https://raw.githubusercontent.com/"
    "mcognetta/lichess-combined-puzzle-game-db/"
    "main/combined_puzzle_db_first_100.ndjson"
)

PUZZLES = []
LOAD_ERROR = None


CURATED_PUZZLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "puzzles_curated.json")


def load_curated_puzzles(path=CURATED_PUZZLE_FILE):
    """Load the bundled, engine-verified puzzle set.

    Every puzzle is replayed with python-chess before it is accepted. The file is
    produced by tools/curate_puzzles.py, which checks each solution with Stockfish.
    Returns an empty list if the file is missing or unreadable.
    """
    if not os.path.isfile(path):
        return []
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return []

    valid = []
    for item in data.get("puzzles", []):
        try:
            board = chess.Board(item["fen"])
            moves = list(item["moves"])
            if not moves:
                continue
            for uci in moves:
                move = chess.Move.from_uci(uci)
                if move not in board.legal_moves:
                    raise ValueError("illegal move in curated puzzle")
                board.push(move)
            valid.append({
                "id": str(item["id"]),
                "fen": item["fen"],
                "moves": moves,
                "rating": int(item.get("rating") or 1200),
                "themes": item.get("themes", ""),
                "url": item.get("url", ""),
            })
        except (KeyError, ValueError, TypeError):
            continue
    return valid


def load_puzzles():
    global PUZZLES, LOAD_ERROR

    curated = load_curated_puzzles()
    if curated:
        PUZZLES = curated
        LOAD_ERROR = None
        return

    try:
        response = requests.get(PUZZLE_URL, timeout=30)
        response.raise_for_status()

        valid = []

        for line in response.text.splitlines():
            try:
                record = json.loads(line)
                data = record.get("puzzle", {})
                original_fen = data.get("FEN")
                raw_moves = data.get("Moves", "").split()

                if not original_fen or len(raw_moves) < 2:
                    continue

                board = chess.Board(original_fen)

                # Validate the complete line.
                for uci in raw_moves:
                    move = chess.Move.from_uci(uci)
                    if move not in board.legal_moves:
                        raise ValueError("Illegal puzzle move")
                    board.push(move)

                # The FEN is before the opponent's preceding move.
                start_board = chess.Board(original_fen)
                first_move = chess.Move.from_uci(raw_moves[0])

                if first_move not in start_board.legal_moves:
                    continue

                start_board.push(first_move)
                solution = raw_moves[1:]

                # Validate the solution from the puzzle's start position.
                check_board = start_board.copy()

                for uci in solution:
                    move = chess.Move.from_uci(uci)
                    if move not in check_board.legal_moves:
                        raise ValueError("Illegal solution move")
                    check_board.push(move)

                valid.append({
                    "id": str(data.get("PuzzleId", len(valid) + 1)),
                    "fen": start_board.fen(),
                    "moves": solution,
                    "rating": int(data.get("Rating") or 1200),
                    "themes": data.get("Themes", ""),
                    "url": data.get("GameUrl", "")
                })

            except (ValueError, TypeError, KeyError):
                continue

        if not valid:
            raise ValueError("No valid puzzles were loaded.")

        PUZZLES = valid
        LOAD_ERROR = None

    except Exception as exc:
        PUZZLES = []
        LOAD_ERROR = str(exc)


def explain_tactics_move(board, move):
    """Factual sentence for a solution move. The SAN is shown separately by the page."""
    clause = describe_move(board, move)
    return clause[:1].upper() + clause[1:]


def puzzle_by_id(puzzle_id):
    return next((p for p in PUZZLES if p["id"] == puzzle_id), None)


@app.route("/tactics")
def tactics_home():
    return render_template("tactics.html")


@app.route("/api/status")
def api_status():
    return jsonify({
        "count": len(PUZZLES),
        "error": LOAD_ERROR
    })


@app.route("/api/puzzle")
def api_puzzle():
    if not PUZZLES:
        return jsonify({
            "error": "The puzzle library is unavailable. Check the server logs and try again."
        }), 503

    difficulty = request.args.get("difficulty", "all")
    theme = request.args.get("theme", "all").lower()
    excluded = set(request.args.get("exclude", "").split(","))

    selected = [p for p in PUZZLES if p["id"] not in excluded]

    if difficulty == "beginner":
        selected = [p for p in selected if p["rating"] < 1400]
    elif difficulty == "intermediate":
        selected = [p for p in selected if 1400 <= p["rating"] < 1900]
    elif difficulty == "advanced":
        selected = [p for p in selected if p["rating"] >= 1900]

    theme_aliases = {
        "fork": ["fork"],
        "pin": ["pin"],
        "skewer": ["skewer"],
        "mate": ["mate"],
        "discovered": ["discoveredattack", "discovered"],
        "sacrifice": ["sacrifice"],
        "endgame": ["endgame"]
    }

    if theme != "all":
        terms = theme_aliases.get(theme, [theme])
        selected = [
            p for p in selected
            if any(term in p["themes"].lower().replace(" ", "") for term in terms)
        ]

    if not selected:
        return jsonify({
            "error": "No puzzles match those filters. Try another theme or difficulty."
        }), 404

    puzzle = random.choice(selected)

    return jsonify({
        "id": puzzle["id"],
        "fen": puzzle["fen"],
        "rating": puzzle["rating"],
        "themes": puzzle["themes"],
        "total": len(PUZZLES),
        "source": puzzle["url"]
    })


@app.route("/api/solution/<puzzle_id>")
def api_solution(puzzle_id):
    puzzle = puzzle_by_id(puzzle_id)

    if puzzle is None:
        return jsonify({"error": "Puzzle not found"}), 404

    board = chess.Board(puzzle["fen"])
    moves = []

    for uci in puzzle["moves"]:
        move = chess.Move.from_uci(uci)

        if move not in board.legal_moves:
            return jsonify({"error": "Puzzle solution failed validation"}), 500

        moves.append({
            "uci": uci,
            "san": board.san(move),
            "color": "white" if board.turn == chess.WHITE else "black",
            "explanation": explain_tactics_move(board, move)
        })

        board.push(move)

    return jsonify({"moves": moves})


@app.errorhandler(404)
def not_found(_error):
    # Preserve JSON responses for the API.
    from flask import jsonify
    return jsonify({"error": "Page not found"}), 404


# Load the puzzle library when the app starts.
load_puzzles()


if __name__ == "__main__":
    app.run(debug=True)
