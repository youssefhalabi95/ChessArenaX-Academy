
"""Stockfish audit for ChessArenaX Endgame Mastery.

Run:
    python analyze_endgame_lessons.py --depth 18 --multipv 3

Requires:
    python -m pip install python-chess

Set STOCKFISH_PATH or pass --stockfish.
Read-only: does not modify endgame_data.py.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

try:
    import chess
    import chess.engine
except ImportError:
    print("ERROR: python-chess missing.")
    print("Install with: python -m pip install python-chess")
    raise SystemExit(2)


def load_lessons(path):
    import importlib.util

    if not path.is_file():
        raise FileNotFoundError(f"Lesson data file not found: {path}")

    spec = importlib.util.spec_from_file_location(
        "chessarenax_endgame_data", path
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    lessons = getattr(module, "LESSONS", None)
    if not isinstance(lessons, (list, tuple)):
        raise ValueError("The data file must define LESSONS as a list or tuple.")

    return list(lessons)


def score_text(score, pov):
    s = score.pov(pov)

    if s.is_mate():
        mate = s.mate()
        if mate is None:
            return "mate (distance unknown)"
        return f"mate in {mate}" if mate > 0 else f"mated in {abs(mate)}"

    cp = s.score()
    return "unknown" if cp is None else f"{cp / 100:+.2f}"


def cp_value(score, pov):
    s = score.pov(pov)
    return None if s.is_mate() else s.score()


def compare_scores(best, selected, pov):
    """Compare paired root searches without treating mate as centipawns."""

    b = best.pov(pov)
    s = selected.pov(pov)

    bc = cp_value(best, pov)
    sc = cp_value(selected, pov)

    if bc is not None and sc is not None:
        loss = max(0, bc - sc)
        return f"Paired-search difference: {loss / 100:.2f} pawns", loss, False

    if b.is_mate():
        bm = b.mate()

        if bm is not None and bm > 0:
            if not s.is_mate() or (s.mate() or 0) < 0:
                return (
                    "Preferred move shows forced mate; "
                    "lesson move does not preserve it.",
                    None,
                    True,
                )

            sm = s.mate()
            if sm is not None and sm > bm:
                return (
                    f"Both retain mate; lesson move is slower "
                    f"(mate in {sm} vs {bm}).",
                    None,
                    False,
                )

            return "Both moves retain a forced mate in this search.", None, False

        if bm is not None and bm < 0:
            if s.is_mate() and (s.mate() or 0) < 0:
                return (
                    "Both moves remain in a forced-mate-losing position.",
                    None,
                    False,
                )

            return "Lesson move may improve on the forced-mate loss.", None, False

    if s.is_mate():
        sm = s.mate()

        if sm is not None and sm < 0:
            return f"Lesson move allows forced mate in {abs(sm)}.", None, True

        return "Lesson move creates a forced mate.", None, False

    return "Mate-aware comparison: scores are not directly comparable.", None, False


def pv_san(board, pv, max_plies=10):
    """Convert a principal variation into readable SAN."""
    temp = board.copy()
    output = []

    for move in list(pv or [])[:max_plies]:
        if move not in temp.legal_moves:
            break

        if temp.turn == chess.WHITE:
            output.append(f"{temp.fullmove_number}.")
        elif not output:
            output.append(f"{temp.fullmove_number}...")

        output.append(temp.san(move))
        temp.push(move)

    return " ".join(output) if output else "(no PV)"


def analyse_position(engine, board, lesson_move, limit, multipv, emit):
    # First search: identify the leading candidate moves.
    scan = engine.analyse(
        board,
        limit,
        multipv=min(multipv, board.legal_moves.count()),
    )

    if isinstance(scan, dict):
        scan = [scan]

    best_move = scan[0].get("pv", [None])[0]

    emit("  Initial Stockfish candidate scan:")

    for rank, info in enumerate(scan, 1):
        pv = info.get("pv", [])
        first = board.san(pv[0]) if pv else "(no move)"

        emit(
            f"    {rank}. {first:<9} "
            f"eval {score_text(info['score'], board.turn)} "
            f"| PV: {pv_san(board, pv, 8)}"
        )

    if best_move is None:
        emit("  REVIEW FLAG: No candidate move returned.")
        return None, False, False

    # Second search: compare both root moves under identical conditions.
    roots = [best_move] if best_move == lesson_move else [
        best_move,
        lesson_move,
    ]

    paired = engine.analyse(
        board,
        limit,
        root_moves=roots,
        multipv=len(roots),
    )

    if isinstance(paired, dict):
        paired = [paired]

    by_move = {
        info["pv"][0]: info
        for info in paired
        if info.get("pv")
    }

    best_info = by_move.get(best_move)
    lesson_info = by_move.get(lesson_move)

    if best_info is None or lesson_info is None:
        emit("  REVIEW FLAG: Paired search did not return both requested moves.")
        return None, False, best_move != lesson_move

    emit(
        f"  Preferred move: {board.san(best_move)} "
        f"| paired eval: {score_text(best_info['score'], board.turn)}"
    )

    emit(
        f"  Lesson move:    {board.san(lesson_move)} "
        f"| paired eval: {score_text(lesson_info['score'], board.turn)}"
    )

    emit(f"  Preferred PV: {pv_san(board, best_info.get('pv', []))}")
    emit(f"  Lesson PV:    {pv_san(board, lesson_info.get('pv', []))}")

    description, loss, mate_issue = compare_scores(
        best_info["score"],
        lesson_info["score"],
        board.turn,
    )

    emit(f"  {description}")

    return loss, mate_issue, best_move != lesson_move


def main():
    parser = argparse.ArgumentParser(
        description="Audit ChessArenaX Endgame Mastery moves with Stockfish"
    )

    parser.add_argument(
        "--data",
        default="endgame_data.py",
        help="Lesson data file (default: endgame_data.py)",
    )

    parser.add_argument(
        "--stockfish",
        default=os.environ.get("STOCKFISH_PATH"),
        help="Stockfish executable path",
    )

    parser.add_argument(
        "--depth",
        type=int,
        default=18,
        help="Search depth (default: 18)",
    )

    parser.add_argument(
        "--multipv",
        type=int,
        default=3,
        help="Initial candidate lines (default: 3)",
    )

    parser.add_argument(
        "--time",
        type=float,
        default=0,
        help="Seconds per position; 0 uses depth",
    )

    args = parser.parse_args()

    if args.depth < 1 or args.multipv < 1 or args.time < 0:
        print("ERROR: depth/multipv must be >= 1 and time cannot be negative.")
        return 2

    if not args.stockfish:
        print("ERROR: Stockfish path not provided.")
        print("Set STOCKFISH_PATH or use --stockfish.")
        return 2

    engine_path = Path(args.stockfish).expanduser()

    if not engine_path.is_file():
        print(f"ERROR: Stockfish executable not found: {engine_path}")
        return 2

    try:
        lessons = load_lessons(Path(args.data).expanduser())

        if not lessons:
            raise ValueError("LESSONS is empty.")

    except Exception as exc:
        print(f"ERROR loading lesson data: {exc}")
        return 2

    limit = (
        chess.engine.Limit(time=args.time)
        if args.time > 0
        else chess.engine.Limit(depth=args.depth)
    )

    report = []
    errors = 0
    warnings = 0
    notes = 0

    def emit(line=""):
        print(line)
        report.append(str(line))

    emit("CHESSARENAX ENDGAME MASTERY — STOCKFISH AUDIT")
    search_label = (
        f"{args.time:.2f}s/position"
        if args.time
        else f"depth {args.depth}"
    )
    emit(
        f"Lessons: {len(lessons)} | Search: {search_label} "
        f"| MultiPV scan: {args.multipv}"
    )
    emit(
        "Finite-depth engine evaluations are estimates, not proofs. "
        "Review flags require human inspection."
    )
    emit("=" * 88)

    try:
        engine = chess.engine.SimpleEngine.popen_uci(str(engine_path))
    except Exception as exc:
        print(f"ERROR: Could not start Stockfish: {exc}")
        return 2

    try:
        for lesson in lessons:
            emit(f"\nLESSON {lesson.get('id', '?')}: {lesson.get('title', 'Untitled')}")
            emit(
                f"Module: {lesson.get('module', 'Unknown')} "
                f"| Level: {lesson.get('level', 'Unknown')}"
            )

            try:
                board = chess.Board(lesson["fen"])
            except Exception as exc:
                emit(f"ERROR: Invalid/missing FEN: {exc}")
                errors += 1
                continue

            if not board.is_valid():
                emit(f"ERROR: Invalid chess position (status={board.status()}).")
                errors += 1
                continue

            steps = lesson.get("solution_steps", [])

            if not isinstance(steps, (list, tuple)) or not steps:
                emit("ERROR: No solution_steps found.")
                errors += 1
                continue

            for ply, step in enumerate(steps, 1):
                if board.is_game_over(claim_draw=False):
                    emit(
                        f"ERROR: Line continues after terminal position "
                        f"before step {ply}."
                    )
                    errors += 1
                    break

                san = str(
                    step.get("san", "")
                    if isinstance(step, dict)
                    else step if isinstance(step, str)
                    else ""
                ).strip()

                if not san:
                    emit(f"ERROR at ply {ply}: step has no SAN.")
                    errors += 1
                    break

                side = "White" if board.turn else "Black"
                move_no = board.fullmove_number

                try:
                    move = board.parse_san(san)
                except Exception as exc:
                    emit(
                        f"ERROR at ply {ply} ({side}): "
                        f"invalid SAN {san!r}: {exc}"
                    )
                    errors += 1
                    break

                emit(
                    f"\n  Before {move_no}{'.' if board.turn else '...'}"
                    f"{san} ({side} to move)"
                )
                emit(f"  FEN: {board.fen()}")

                try:
                    loss, mate_issue, differs = analyse_position(
                        engine,
                        board,
                        move,
                        limit,
                        args.multipv,
                        emit,
                    )

                    if mate_issue:
                        emit(
                            "  REVIEW FLAG: Inspect forced-mate "
                            "implications and the full line."
                        )
                        warnings += 1

                    elif loss is not None and loss >= 200:
                        emit(
                            "  REVIEW FLAG: Lesson move trails by at least "
                            "2.00 pawns in paired search."
                        )
                        warnings += 1

                    elif loss is not None and loss >= 80:
                        emit(
                            "  REVIEW FLAG: Lesson move trails by at least "
                            "0.80 pawns; inspect alternatives."
                        )
                        warnings += 1

                    elif loss is not None and loss >= 30:
                        emit(
                            "  NOTE: Modest engine preference for another "
                            "move; human review recommended."
                        )
                        notes += 1

                    elif differs:
                        emit(
                            "  NOTE: Preferred move differs, but the score "
                            "gap is small or mate-aware."
                        )
                        notes += 1

                except Exception as exc:
                    emit(f"  ENGINE ERROR: {exc}")
                    errors += 1

                board.push(move)

                if board.is_checkmate():
                    emit("  Result after move: CHECKMATE.")
                elif board.is_stalemate():
                    emit("  Result after move: STALEMATE.")
                elif board.is_insufficient_material():
                    emit("  Result after move: DRAW by insufficient material.")

            status = (
                "checkmate" if board.is_checkmate()
                else "stalemate" if board.is_stalemate()
                else "draw" if board.is_game_over(claim_draw=False)
                else "ongoing"
            )

            emit(f"\n  Final FEN: {board.fen()}")
            emit(f"  Final status: {status}")

    finally:
        engine.quit()

    emit("\n" + "=" * 88)
    emit(
        f"AUDIT COMPLETE | Lessons: {len(lessons)} | "
        f"Errors: {errors} | Review flags: {warnings} | Notes: {notes}"
    )
    emit(
        "This checks legal scripted moves and engine preferences. "
        "It does NOT certify explanations or teaching quality."
    )

    output = Path("endgame_engine_audit.txt")
    output.write_text("\n".join(report) + "\n", encoding="utf-8")

    print(f"\nReport saved to: {output.resolve()}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
