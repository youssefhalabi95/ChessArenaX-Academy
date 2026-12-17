"""Play room: games against another signed-in player of similar rating.

Computer games use the engine route in endgame_room.py directly from the browser.
Player games are stored here. Every move is checked on the server with python-chess,
and ratings change only for finished player games (Elo, K = 32)."""
import random
import sqlite3
import time

import chess
from flask import Blueprint, abort, jsonify, render_template, request, session

from auth_payment import _db

play_bp = Blueprint("play", __name__)

START_RATING = 1200
K_FACTOR = 32
MATCH_WINDOW = 200          # rating points either side for an automatic pairing
QUEUE_TIMEOUT = 15 * 60     # seconds before an unmatched search expires


def init_play_db():
    with _db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS ratings (
            user_id INTEGER PRIMARY KEY,
            rating INTEGER NOT NULL DEFAULT 1200,
            games INTEGER NOT NULL DEFAULT 0
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS match_queue (
            user_id INTEGER PRIMARY KEY,
            rating INTEGER NOT NULL,
            joined_at REAL NOT NULL
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS play_games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            white_id INTEGER NOT NULL,
            black_id INTEGER NOT NULL,
            white_rating INTEGER NOT NULL,
            black_rating INTEGER NOT NULL,
            moves TEXT NOT NULL DEFAULT '',
            status TEXT NOT NULL DEFAULT 'active',
            result TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")


def _user_id():
    return session.get("user_id")


def _csrf_ok():
    sent = request.headers.get("X-CSRF-Token", "")
    saved = session.get("csrf_token", "")
    return bool(sent and saved and sent == saved)


def _rating(conn, user_id):
    row = conn.execute("SELECT rating, games FROM ratings WHERE user_id = ?", (user_id,)).fetchone()
    if row is None:
        conn.execute("INSERT INTO ratings(user_id, rating, games) VALUES(?, ?, 0)", (user_id, START_RATING))
        return START_RATING, 0
    return row["rating"], row["games"]


def _game_view(conn, game_id, user_id):
    row = conn.execute("SELECT * FROM play_games WHERE id = ?", (game_id,)).fetchone()
    if row is None or user_id not in (row["white_id"], row["black_id"]):
        return None
    board = chess.Board()
    for uci in row["moves"].split():
        board.push_uci(uci)
    my_color = "white" if row["white_id"] == user_id else "black"
    opponent_rating = row["black_rating"] if my_color == "white" else row["white_rating"]
    my_rating = row["white_rating"] if my_color == "white" else row["black_rating"]
    return {
        "id": row["id"],
        "fen": board.fen(),
        "moves": row["moves"].split(),
        "turn": "white" if board.turn == chess.WHITE else "black",
        "my_color": my_color,
        "status": row["status"],
        "result": row["result"],
        "my_rating": my_rating,
        "opponent_rating": opponent_rating,
        "in_check": board.is_check(),
    }


def _active_game_for(conn, user_id):
    return conn.execute(
        "SELECT id FROM play_games WHERE status = 'active' AND (white_id = ? OR black_id = ?) ORDER BY id DESC LIMIT 1",
        (user_id, user_id),
    ).fetchone()


def _apply_result(conn, game_row, result):
    """result: '1-0', '0-1' or '1/2-1/2'. Updates both ratings once."""
    white_id, black_id = game_row["white_id"], game_row["black_id"]
    white_rating, _ = _rating(conn, white_id)
    black_rating, _ = _rating(conn, black_id)
    score_white = {"1-0": 1.0, "0-1": 0.0}.get(result, 0.5)
    expected_white = 1 / (1 + 10 ** ((black_rating - white_rating) / 400))
    new_white = round(white_rating + K_FACTOR * (score_white - expected_white))
    new_black = round(black_rating + K_FACTOR * ((1 - score_white) - (1 - expected_white)))
    for user_id, value in ((white_id, new_white), (black_id, new_black)):
        conn.execute("UPDATE ratings SET rating = ?, games = games + 1 WHERE user_id = ?", (value, user_id))


@play_bp.get("/play")
def play_home():
    user_id = _user_id()
    rating = None
    if user_id:
        with _db() as conn:
            rating, _ = _rating(conn, user_id)
    return render_template("play.html", signed_in=bool(user_id), rating=rating)


@play_bp.get("/api/play/state")
def play_state():
    user_id = _user_id()
    if not user_id:
        return jsonify({"signed_in": False})
    with _db() as conn:
        rating, games = _rating(conn, user_id)
        active = _active_game_for(conn, user_id)
        queued = conn.execute("SELECT 1 FROM match_queue WHERE user_id = ?", (user_id,)).fetchone() is not None
        game = _game_view(conn, active["id"], user_id) if active else None
    return jsonify({"signed_in": True, "rating": rating, "games": games, "queued": queued, "game": game})


@play_bp.post("/api/play/queue")
def join_queue():
    user_id = _user_id()
    if not user_id:
        return jsonify({"error": "Sign in to play another player."}), 401
    if not _csrf_ok():
        abort(400, description="Could not verify this request. Refresh the page and try again.")
    with _db() as conn:
        if _active_game_for(conn, user_id):
            return jsonify({"error": "Finish your current game first."}), 409
        rating, _ = _rating(conn, user_id)
        cutoff = time.time() - QUEUE_TIMEOUT
        conn.execute("DELETE FROM match_queue WHERE joined_at < ?", (cutoff,))
        opponent = conn.execute(
            """SELECT user_id, rating FROM match_queue
               WHERE user_id != ? AND ABS(rating - ?) <= ?
               ORDER BY joined_at ASC LIMIT 1""",
            (user_id, rating, MATCH_WINDOW),
        ).fetchone()
        if opponent is None:
            conn.execute("INSERT OR REPLACE INTO match_queue(user_id, rating, joined_at) VALUES(?, ?, ?)",
                         (user_id, rating, time.time()))
            return jsonify({"queued": True, "matched": False})
        conn.execute("DELETE FROM match_queue WHERE user_id IN (?, ?)", (user_id, opponent["user_id"]))
        opp_rating, _ = _rating(conn, opponent["user_id"])
        white, black = (user_id, opponent["user_id"]) if random.random() < 0.5 else (opponent["user_id"], user_id)
        w_rating = rating if white == user_id else opp_rating
        b_rating = opp_rating if white == user_id else rating
        cur = conn.execute(
            "INSERT INTO play_games(white_id, black_id, white_rating, black_rating) VALUES(?, ?, ?, ?)",
            (white, black, w_rating, b_rating),
        )
        return jsonify({"queued": False, "matched": True, "game_id": cur.lastrowid})


@play_bp.post("/api/play/queue/leave")
def leave_queue():
    user_id = _user_id()
    if not user_id:
        return jsonify({"error": "Sign in first."}), 401
    if not _csrf_ok():
        abort(400, description="Could not verify this request. Refresh the page and try again.")
    with _db() as conn:
        conn.execute("DELETE FROM match_queue WHERE user_id = ?", (user_id,))
    return jsonify({"queued": False})


@play_bp.get("/api/play/games/<int:game_id>")
def get_game(game_id):
    user_id = _user_id()
    if not user_id:
        return jsonify({"error": "Sign in first."}), 401
    with _db() as conn:
        view = _game_view(conn, game_id, user_id)
    if view is None:
        return jsonify({"error": "Game not found."}), 404
    return jsonify(view)


@play_bp.post("/api/play/games/<int:game_id>/move")
def play_move(game_id):
    user_id = _user_id()
    if not user_id:
        return jsonify({"error": "Sign in first."}), 401
    if not _csrf_ok():
        abort(400, description="Could not verify this request. Refresh the page and try again.")
    uci = str((request.get_json(silent=True) or {}).get("uci", "")).strip().lower()
    with _db() as conn:
        row = conn.execute("SELECT * FROM play_games WHERE id = ?", (game_id,)).fetchone()
        if row is None or user_id not in (row["white_id"], row["black_id"]):
            return jsonify({"error": "Game not found."}), 404
        if row["status"] != "active":
            return jsonify({"error": "This game is already finished."}), 409
        board = chess.Board()
        for move_uci in row["moves"].split():
            board.push_uci(move_uci)
        my_color = chess.WHITE if row["white_id"] == user_id else chess.BLACK
        if board.turn != my_color:
            return jsonify({"error": "It is not your turn."}), 409
        try:
            move = chess.Move.from_uci(uci)
        except ValueError:
            return jsonify({"error": "That move is not in a valid format."}), 400
        if move not in board.legal_moves:
            return jsonify({"error": "That move is not legal in this position."}), 400
        board.push(move)
        moves = (row["moves"] + " " + uci).strip()
        status, result = "active", ""
        if board.is_game_over(claim_draw=True):
            status = "finished"
            result = board.result(claim_draw=True)
            _apply_result(conn, row, result)
        conn.execute("UPDATE play_games SET moves = ?, status = ?, result = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                     (moves, status, result, game_id))
        view = _game_view(conn, game_id, user_id)
    return jsonify(view)


@play_bp.post("/api/play/games/<int:game_id>/resign")
def resign(game_id):
    user_id = _user_id()
    if not user_id:
        return jsonify({"error": "Sign in first."}), 401
    if not _csrf_ok():
        abort(400, description="Could not verify this request. Refresh the page and try again.")
    with _db() as conn:
        row = conn.execute("SELECT * FROM play_games WHERE id = ?", (game_id,)).fetchone()
        if row is None or user_id not in (row["white_id"], row["black_id"]):
            return jsonify({"error": "Game not found."}), 404
        if row["status"] != "active":
            return jsonify({"error": "This game is already finished."}), 409
        result = "0-1" if row["white_id"] == user_id else "1-0"
        _apply_result(conn, row, result)
        conn.execute("UPDATE play_games SET status = 'finished', result = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                     (result, game_id))
        view = _game_view(conn, game_id, user_id)
    return jsonify(view)
