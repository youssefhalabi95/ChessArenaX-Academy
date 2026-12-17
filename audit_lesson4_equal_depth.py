"""Equal-depth, legal-move comparison for ChessArenaX Endgame Mastery Lesson 4.

Run from the project folder:
  python audit_lesson4_equal_depth.py --stockfish "C:\\path\\to\\stockfish.exe" --depth 18

Unlike the original MultiPV-vs-single-PV comparison, this script searches every
legal candidate move separately at the same requested depth before comparing.
It is an engine aid, not a proof of the position's theoretical result.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import chess
import chess.engine
from endgame_data import LESSONS


def fmt(score: chess.engine.PovScore, pov: chess.Color) -> str:
    s = score.pov(pov)
    if s.is_mate():
        n = s.mate()
        if n is None:
            return "mate (distance unknown)"
        return f"mate in {n}" if n > 0 else f"mated in {abs(n)}"
    cp = s.score()
    return "unknown" if cp is None else f"{cp / 100:+.2f}"


def numeric(score: chess.engine.PovScore, pov: chess.Color) -> int:
    value = score.pov(pov).score(mate_score=100000)
    return 0 if value is None else value


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stockfish", required=True, help="Full path to Stockfish executable")
    ap.add_argument("--depth", type=int, default=18)
    ap.add_argument("--plies", type=int, default=6, help="Number of scripted plies to inspect (default 6)")
    args = ap.parse_args()
    exe = Path(args.stockfish).expanduser()
    if not exe.is_file():
        raise SystemExit(f"Stockfish executable not found: {exe}")
    lesson = next((x for x in LESSONS if x.get("id") == 4), None)
    if lesson is None:
        raise SystemExit("Lesson id 4 not found in endgame_data.LESSONS")
    board = chess.Board(lesson["fen"])
    steps = lesson.get("solution_steps", [])
    if not steps:
        raise SystemExit("Lesson 4 has no solution_steps")

    print("LESSON 4 — EQUAL-DEPTH MOVE COMPARISON")
    print(f"Title: {lesson.get('title', 'Untitled')} | Requested depth: {args.depth}")
    print("Each legal move is searched separately at the same depth. Scores are from the mover's perspective.")
    print("Finite-depth engine estimates are not mathematical proof.\n")
    engine = chess.engine.SimpleEngine.popen_uci(str(exe))
    try:
        for ply, step in enumerate(steps[:args.plies], start=1):
            san = step.get("san", "")
            try:
                selected = board.parse_san(san)
            except ValueError as exc:
                print(f"ERROR: scripted SAN {san!r} is illegal at ply {ply}: {exc}")
                return 2
            mover = board.turn
            side = "White" if mover else "Black"
            print(f"Ply {ply}: {side} to move — lesson move {san}")
            print(f"FEN: {board.fen()}")
            scored = []
            for move in list(board.legal_moves):
                info = engine.analyse(board, chess.engine.Limit(depth=args.depth), root_moves=[move])
                score = info["score"]
                scored.append((numeric(score, mover), move, score, info.get("depth", "?")))
            scored.sort(key=lambda x: x[0], reverse=True)
            for rank, (_, move, score, actual_depth) in enumerate(scored[:8], start=1):
                mark = "  <-- lesson move" if move == selected else ""
                print(f"  {rank:>2}. {board.san(move):<8} {fmt(score, mover):>16}  depth {actual_depth}{mark}")
            if selected not in [x[1] for x in scored[:8]]:
                chosen = next(x for x in scored if x[1] == selected)
                print(f"  Lesson move {san}: {fmt(chosen[2], mover)} at depth {chosen[3]} (outside displayed top 8)")
            board.push(selected)
            if board.is_game_over():
                print(f"Position became terminal after {san}: {board.result()}")
                break
            print()
    finally:
        engine.quit()
    print("Completed. Do not edit the lesson yet; share this output for review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
