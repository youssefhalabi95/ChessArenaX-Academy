"""Endgame Mastery routes and the ChessArenaX Computer Opponent.

The computer opponent is a UCI engine (Stockfish when it is installed and
configured). The engine is only used when it is configured and responding;
there is no random-move fallback. Every failure is returned as a JSON error
with a readable message and a stable ``code`` the browser can show.
"""
from __future__ import annotations

import atexit
import os
import shutil
import threading

from flask import Blueprint, jsonify, render_template, request
import chess
import chess.engine

from endgame_data import LESSONS, MODULES

endgame_bp = Blueprint("endgame", __name__)

# Short, bounded thinking times keep the web app responsive. "Skill Level" is
# applied when the installed engine supports it.
DIFFICULTIES = {
    "beginner": {"time": 0.35, "skill": 2},
    "intermediate": {"time": 0.80, "skill": 10},
    "advanced": {"time": 1.50, "skill": 20},
}

# Hard limit for one engine reply, including process overhead.
ENGINE_REPLY_TIMEOUT = 20.0

_ENGINE = None
_ENGINE_LOCK = threading.Lock()

# The developer's Windows installation. Used only if the file exists.
_LOCAL_WINDOWS_STOCKFISH = (
    r"C:\Users\youss\OneDrive\Documentos\Youssef\Chess Tools\stockfish"
    r"\stockfish-windows-x86-64-universal.exe"
)


class EngineUnavailable(RuntimeError):
    """Raised when no usable engine executable is configured or it cannot start."""


def _candidate_engine_paths():
    configured = os.environ.get("STOCKFISH_PATH", "").strip().strip('"')
    if configured:
        yield configured
    discovered = shutil.which("stockfish")
    if discovered:
        yield discovered
    for candidate in (
        _LOCAL_WINDOWS_STOCKFISH,
        "/usr/games/stockfish",
        "/usr/bin/stockfish",
        "/usr/local/bin/stockfish",
        "/opt/homebrew/bin/stockfish",
    ):
        yield candidate


def _resolve_stockfish_path():
    checked = []
    for candidate in _candidate_engine_paths():
        if candidate and candidate not in checked:
            checked.append(candidate)
            if os.path.isfile(candidate) and (os.name == "nt" or os.access(candidate, os.X_OK)):
                return candidate
    if os.environ.get("STOCKFISH_PATH", "").strip():
        raise EngineUnavailable(
            "Stockfish was not found at STOCKFISH_PATH. Check the path and make sure the "
            "file is an executable for this operating system."
        )
    raise EngineUnavailable(
        "The computer opponent needs a Stockfish executable. Set STOCKFISH_PATH to the "
        "Stockfish file, or install Stockfish and add it to PATH."
    )


def _discard_engine():
    global _ENGINE
    engine, _ENGINE = _ENGINE, None
    if engine is not None:
        try:
            engine.quit()
        except Exception:
            try:
                engine.close()
            except Exception:
                pass


def _get_stockfish_engine():
    """Start the engine once and reuse it while its UCI process stays healthy."""
    global _ENGINE
    if _ENGINE is not None:
        try:
            _ENGINE.ping()
            return _ENGINE
        except Exception:
            _discard_engine()

    path = _resolve_stockfish_path()
    try:
        engine = chess.engine.SimpleEngine.popen_uci(path, timeout=15)
    except Exception as exc:  # wrong architecture, not executable, bad UCI output
        raise EngineUnavailable(f"Stockfish at {path} could not be started ({exc}).") from exc
    options = {}
    if "Threads" in engine.options:
        options["Threads"] = 2
    if "Hash" in engine.options:
        options["Hash"] = 64
    if options:
        engine.configure(options)
    _ENGINE = engine
    return engine


def _close_stockfish_engine():
    with _ENGINE_LOCK:
        _discard_engine()


atexit.register(_close_stockfish_engine)


def engine_status():
    """Report whether the engine can start, without playing a move."""
    with _ENGINE_LOCK:
        try:
            engine = _get_stockfish_engine()
            return {
                "available": True,
                "engine": engine.id.get("name", "UCI engine"),
                "error": None,
            }
        except EngineUnavailable as exc:
            return {"available": False, "engine": None, "error": str(exc)}
        except Exception as exc:
            return {"available": False, "engine": None, "error": f"Engine error: {exc}"}


def _play_with_timeout(engine, board, limit, options, timeout_s):
    """Run engine.play in a worker thread so a stalled engine cannot block the server."""
    outcome = {}

    def worker():
        try:
            outcome["result"] = engine.play(board, limit, options=options)
        except BaseException as exc:  # reported to the caller below
            outcome["error"] = exc

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    thread.join(timeout_s)
    if thread.is_alive():
        raise TimeoutError("The engine did not reply in time.")
    if "error" in outcome:
        raise outcome["error"]
    return outcome["result"]


def choose_move(board: chess.Board, difficulty: str):
    """Return a legal engine move. Restarts the engine once if its process died."""
    settings = DIFFICULTIES[difficulty]
    with _ENGINE_LOCK:
        last_error = None
        for attempt in range(2):
            try:
                engine = _get_stockfish_engine()
                options = {}
                if "Skill Level" in engine.options:
                    options["Skill Level"] = settings["skill"]
                result = _play_with_timeout(
                    engine,
                    board,
                    chess.engine.Limit(time=settings["time"]),
                    options,
                    ENGINE_REPLY_TIMEOUT,
                )
                if result.move is None or result.move not in board.legal_moves:
                    raise EngineUnavailable("The engine did not return a legal move.")
                return result.move
            except EngineUnavailable as exc:
                last_error = exc
                _discard_engine()
                break  # configuration problems will not fix themselves on retry
            except (chess.engine.EngineError, chess.engine.EngineTerminatedError,
                    OSError, TimeoutError) as exc:
                last_error = exc
                _discard_engine()
        raise EngineUnavailable(f"The computer engine failed: {last_error}")


@endgame_bp.get("/endgame")
def endgame_home():
    return render_template("endgame.html", modules=MODULES, lesson_count=len(LESSONS))


@endgame_bp.get("/api/endgame/lessons")
def endgame_lessons():
    return jsonify({"lessons": LESSONS, "modules": MODULES})


@endgame_bp.get("/api/endgame/engine-status")
def endgame_engine_status():
    return jsonify(engine_status())


@endgame_bp.post("/api/endgame/computer-move")
def endgame_computer_move():
    payload = request.get_json(silent=True) or {}
    fen = payload.get("fen", "")
    difficulty = str(payload.get("difficulty", "intermediate")).lower()
    if difficulty not in DIFFICULTIES:
        return jsonify({"error": "Choose beginner, intermediate or advanced.", "code": "bad_request"}), 400
    try:
        board = chess.Board(str(fen))
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid chess position.", "code": "bad_position"}), 400

    if not board.is_valid():
        return jsonify({"error": "This position is not a valid chess position.", "code": "bad_position"}), 400
    if board.is_game_over(claim_draw=True):
        return jsonify({"error": "The game is already over.", "code": "game_over"}), 400

    try:
        move = choose_move(board, difficulty)
    except EngineUnavailable as exc:
        return jsonify({"error": str(exc), "code": "engine_unavailable"}), 503
    except Exception as exc:  # never let an unexpected engine error become an HTML 500
        return jsonify({"error": f"The computer engine failed: {exc}", "code": "engine_error"}), 503

    san = board.san(move)
    board.push(move)
    return jsonify({
        "move": {
            "from": chess.square_name(move.from_square),
            "to": chess.square_name(move.to_square),
            "promotion": chess.piece_symbol(move.promotion) if move.promotion else None,
        },
        "uci": move.uci(),
        "san": san,
        "fen": board.fen(),
        "game_over": board.is_game_over(claim_draw=True),
        "result": board.result(claim_draw=True),
        "difficulty": difficulty,
    })
