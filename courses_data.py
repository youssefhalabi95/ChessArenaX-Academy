"""Course content. Exercises are verified puzzles from puzzles_curated.json (engine-checked).

Each exercise's move-by-move explanations are generated from the board with describe_move,
so they always match the position. Lesson text is written for this course."""
import json
import os

import chess

from move_explainer import describe_move

_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "puzzles_curated.json"), encoding="utf-8") as _f:
    _PUZZLES = {p["id"]: p for p in json.load(_f)["puzzles"]}


def _exercise(puzzle_id, prompt=None):
    """Build an exercise from a curated puzzle, with a step-by-step explanation."""
    puzzle = _PUZZLES[puzzle_id]
    board = chess.Board(puzzle["fen"])
    side = "White" if board.turn == chess.WHITE else "Black"
    steps = []
    for ply, uci in enumerate(puzzle["moves"], start=1):
        move = chess.Move.from_uci(uci)
        mover = "Your move" if ply % 2 == 1 else "Reply"
        san = board.san(move)
        text = describe_move(board, move)
        steps.append({"ply": ply, "label": mover, "san": san, "text": text[0].upper() + text[1:]})
        board.push(move)
    return {
        "id": puzzle_id,
        "fen": puzzle["fen"],
        "moves": puzzle["moves"],
        "prompt": prompt or f"{side} to move. Find the best move.",
        "steps": steps,
        "checkmate": board.is_checkmate(),
    }


COURSES = {
    "calculation-with-forcing-moves": {
        "slug": "calculation-with-forcing-moves",
        "title": "Calculation with forcing moves",
        "subtitle": "Learn to find winning moves by looking at checks, captures and threats first.",
        "lessons": [
            {
                "number": 1,
                "free": True,
                "title": "What is a forcing move?",
                "paragraphs": [
                    "A forcing move leaves your opponent very few sensible replies. A check must be answered, a threat must be dealt with, and a capture often demands a recapture.",
                    "When you calculate, start with forcing moves. Each one cuts down the number of replies you need to check, so you can look further ahead and find winning sequences faster.",
                    "In the exercise below, the rook move is forcing and ends the game at once. Find it, then read the explanation to see why the other replies fail.",
                ],
                "exercises": [_exercise("00FHX")],
            },
            {
                "number": 2,
                "free": False,
                "title": "Checks: the most forcing move",
                "paragraphs": [
                    "A check leaves the opponent only three ways out: block the check, capture the checking piece, or move the king. Often only one of these works.",
                    "Before you play a check, count the replies. If there is only one legal answer, you already know the next move, so calculate the position after it.",
                    "A check is not always good. Ask what happens after the king moves: a check that gives the king a safe square can waste your advantage.",
                ],
                "exercises": [_exercise("00HHN"), _exercise("0088O")],
            },
            {
                "number": 3,
                "free": False,
                "title": "Captures that win material",
                "paragraphs": [
                    "A capture is forcing when it wins something that cannot be defended, or when the opponent must recapture and you gain in the exchange.",
                    "Before you capture, check whether the piece you take is protected. If it is undefended, the capture wins material outright. If it is defended, count the exchange: capture, recapture, capture again.",
                    "Watch for pieces that are hanging: a piece that is attacked and has no defender is an invitation.",
                ],
                "exercises": [_exercise("00LI0"), _exercise("00IpT")],
            },
            {
                "number": 4,
                "free": False,
                "title": "Threats: forks, pins and skewers",
                "paragraphs": [
                    "A threat forces your opponent to respond to something new. Three common threats are the fork, which attacks two pieces at once; the pin, which fixes a piece to one behind it; and the skewer, which attacks a valuable piece so that the piece behind it is exposed when the first one moves.",
                    "To find a fork, look at squares that a knight or queen could reach and check which two enemy pieces they attack. For pins and skewers, look along lines (ranks, files and diagonals) that pass through an enemy piece to a more valuable target.",
                ],
                "exercises": [_exercise("00Aas"), _exercise("008D5"), _exercise("0039T")],
            },
            {
                "number": 5,
                "free": False,
                "title": "Ordering your candidate moves",
                "paragraphs": [
                    "Often you have several forcing moves. Try them in a fixed order: checks first, then captures of undefended pieces, then threats. This keeps you from missing a simple line while you look at a more complicated one.",
                    "Run each candidate through the same two questions: what is the opponent's best reply, and does my position improve after it? Discard any move that fails the second question.",
                ],
                "exercises": [_exercise("00EoE"), _exercise("00HEx"), _exercise("004kB")],
            },
            {
                "number": 6,
                "free": False,
                "title": "Following a forcing line to the end",
                "paragraphs": [
                    "A forcing line can last several moves. The trick is to keep every reply forced: at each step, list the opponent's legal answers and check that only one of them is reasonable.",
                    "When the line becomes quiet, stop and evaluate the position. Count material, king safety and the activity of your pieces before you decide whether the line really wins.",
                ],
                "exercises": [_exercise("00FHO"), _exercise("00LRq"), _exercise("00NGM")],
            },
            {
                "number": 7,
                "free": False,
                "title": "When a quiet move is better",
                "paragraphs": [
                    "Not every strong move is forcing. A quiet move can improve a piece, cover a square that the opponent needs, or stop the opponent's counter-attack before you start your own.",
                    "If you have a winning check, also ask whether a quiet move wins more. Choose the move that keeps the advantage with the fewest risks.",
                ],
                "exercises": [_exercise("00H2L"), _exercise("00EJb")],
            },
            {
                "number": 8,
                "free": False,
                "title": "Practice set",
                "paragraphs": [
                    "These positions mix the ideas from the course. Try to find the answer yourself before you look at the explanation.",
                    "Afterwards, tick the lesson as completed on the course page. Your ticks are saved to your account and can be unticked at any time.",
                ],
                "exercises": [_exercise("0042j"), _exercise("001gi"), _exercise("00KVb")],
            },
        ],
    }
}


COURSES["rook-endgames-cut-off"] = {
    "slug": "rook-endgames-cut-off",
    "title": "Rook endgames: cutting off the king",
    "subtitle": "Rook endings decide many games. Learn how to cut the king off, use zugzwang, and recognise the Lucena and Philidor positions.",
    "sources": [
        {"title": "Lucena position (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Lucena_position"},
        {"title": "Philidor position (Wikipedia)", "url": "https://EN.wikipedia.com/wiki/Philidor_position"},
        {"title": "Zugzwang (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Zugzwang"},
        {"title": "The Two Rook Endings You Must Know (Chess.com)", "url": "https://www.chess.com/article/view/the-two-rook-endings-you-must-know"},
    ],
    "lessons": [
        {
            "number": 1,
            "free": True,
            "title": "Why rook endings are special",
            "paragraphs": [
                "Many rook-and-pawn endings, when played accurately, reach one of two theoretical positions. The Lucena position favours the side with the pawn: it can be won by building a bridge with the rook. The Philidor position is a drawing set-up for the defender, who keeps the rook on the rank in front of the pawn and checks the attacking king from behind.",
                "The side with the pawn wants to reach Lucena. The defender wants Philidor. Knowing both pictures tells you which plan to steer toward.",
                "In the exercise below, the rook move takes control of a file and cuts the enemy king off. Find it and read why the other rook moves are weaker.",
            ],
            "exercises": [_exercise("006yP")],
        },
        {
            "number": 2,
            "free": False,
            "title": "Cutting the king off",
            "paragraphs": [
                "A rook placed on a rank or file can stop the enemy king from crossing to the other side. Once the king is cut off, your pawn or rook can advance without the king interfering.",
                "Before moving the rook, check whether the king can still reach the squares in front of your pawn. If it can, the cut-off is incomplete and the plan can fail.",
            ],
            "exercises": [_exercise("00Kd8"), _exercise("00D12")],
        },
        {
            "number": 3,
            "free": False,
            "title": "Zugzwang in rook endings",
            "paragraphs": [
                "Zugzwang is a position where every move makes things worse for the side to move. Positions with zugzwang occur fairly often in endgames, and they often decide the result when the king cannot improve its position.",
                "When both sides have few free moves, count tempo. Often the winning move is a quiet rook move that keeps the opponent's king boxed in, so that the opponent must give ground on the next move.",
            ],
            "exercises": [_exercise("00MHi")],
        },
    ],
}

COURSES["deflection-attraction"] = {
    "slug": "deflection-attraction",
    "title": "Deflection and attraction",
    "subtitle": "Two forcing tactics that move a defender or the king off its square. Often overlooked by players who only search for forks and pins.",
    "sources": [
        {"title": "Decoy (chess) (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Decoy_(chess)"},
        {"title": "Deflection (chess) (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Deflection_(chess)"},
        {"title": "Zwischenzug (Wikipedia)", "url": "https://EN.wikipedia.com/wiki/Zwischenzug"},
        {"title": "Deflection tactics (Chess.com blog)", "url": "https://www.chess.com/blog/nicholasplayschess/nbc-5-deflection-tactics-in-chess"},
    ],
    "lessons": [
        {
            "number": 1,
            "free": True,
            "title": "Attraction: luring the king or a piece",
            "paragraphs": [
                "A decoy is a tactic that lures an enemy piece off its square and away from its defensive role. When the piece decoyed is the king, the tactic is called attraction.",
                "Often the lure is a sacrifice on a square. If the enemy piece takes it, the piece leaves its post and something else falls. Look for captures that a defender would be forced to make.",
                "In the exercise below, the rook move offers something that pulls the defender away. Find it and read the explanation.",
            ],
            "exercises": [_exercise("004RF")],
        },
        {
            "number": 2,
            "free": False,
            "title": "Attraction with checks",
            "paragraphs": [
                "A check can do the luring. If the king must step onto a square it does not want, the next move can win material or finish the attack.",
                "Before giving a check, list the king's possible squares afterwards. The attraction works only if every one of them leaves the king exposed.",
            ],
            "exercises": [_exercise("00IFk"), _exercise("006wz")],
        },
        {
            "number": 3,
            "free": False,
            "title": "Deflection: removing the guard",
            "paragraphs": [
                "A deflection forces an enemy piece to leave the square, rank or file it occupies, so that something important is exposed. Often the defender is the only piece guarding a square or a key piece.",
                "To spot one, look for the piece that is doing a job for the opponent. Ask which square or piece would become unguarded if it moved.",
            ],
            "exercises": [_exercise("00DkJ")],
        },
        {
            "number": 4,
            "free": False,
            "title": "The intermezzo (in-between move)",
            "paragraphs": [
                "A zwischenzug, or intermezzo, is a move that replaces the expected reply. Instead of recapturing, the player first makes a forcing move, and only later makes the expected recapture.",
                "When your opponent expects a simple recapture, ask whether an in-between move with a threat gains something first.",
            ],
            "exercises": [_exercise("00Htd")],
        },
        {
            "number": 5,
            "free": False,
            "title": "Clearance and practice",
            "paragraphs": [
                "Clearance means moving a piece off a line so that another piece can use it. Sometimes a sacrifice clears the way to a king or to a key square.",
                "The exercises below mix the ideas from this course. Try each one before you look at the explanation.",
            ],
            "exercises": [_exercise("00KYC"), _exercise("001w5")],
        },
    ],
}


def get_course(slug):
    return COURSES.get(slug)
