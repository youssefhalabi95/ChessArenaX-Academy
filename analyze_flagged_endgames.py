"""Focused Stockfish analysis for the Endgame Mastery lessons flagged in the first audit.

Run from the project root:
  python analyze_flagged_endgames.py --depth 18 --multipv 3 --plies 12

Set STOCKFISH_PATH to your Stockfish executable first.
This script is read-only and does not modify lesson data.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import chess
import chess.engine
from endgame_data import LESSONS

# Lessons whose first audit identified meaningful move/line concerns.
TARGET_IDS = {3, 4, 5, 6, 7, 8, 11, 12}


def describe_score(score: chess.engine.PovScore, pov: chess.Color) -> str:
    value = score.pov(pov)
    if value.is_mate():
        mate = value.mate()
        if mate is None:
            return "mate (distance unknown)"
        return f"mate in {mate}" if mate > 0 else f"mated in {abs(mate)}"
    cp = value.score()
    return "unknown" if cp is None else f"{cp / 100:+.2f}"


def pv_to_san(board: chess.Board, pv: list[chess.Move], max_plies: int) -> str:
    temp = board.copy()
    san_moves = []
    for move in pv[:max_plies]:
        if move not in temp.legal_moves:
            san_moves.append("[illegal PV move]")
            break
        san_moves.append(temp.san(move))
        temp.push(move)
        if temp.is_game_over():
            break
    return " ".join(san_moves) if san_moves else "(no principal variation)"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stockfish", default=os.environ.get("STOCKFISH_PATH"))
    parser.add_argument("--depth", type=int, default=18)
    parser.add_argument("--multipv", type=int, default=3)
    parser.add_argument("--plies", type=int, default=12)
    args = parser.parse_args()

    if not args.stockfish or not Path(args.stockfish).is_file():
        print("ERROR: Stockfish executable not found. Set STOCKFISH_PATH.")
        return 2

    targets = [lesson for lesson in LESSONS if lesson.get("id") in TARGET_IDS]
    lines = [
        "CHESSARENAX — FOCUSED ENDGAME ANALYSIS",
        f"Lessons: {[lesson['id'] for lesson in targets]} | Depth: {args.depth} | MultiPV: {args.multipv} | PV plies: {args.plies}",
        "Scores are shown from the side-to-move perspective at the root position.",
        "A principal variation is an engine line, not a guarantee of a forced result.",
        "=" * 78,
    ]

    engine = chess.engine.SimpleEngine.popen_uci(args.stockfish)
    try:
        for lesson in targets:
            board = chess.Board(lesson["fen"])
            lines.append("")
            lines.append(f"LESSON {lesson['id']}: {lesson['title']}")
            lines.append(f"FEN: {board.fen()}")
            lines.append(f"Current scripted line: {' '.join(step['san'] for step in lesson.get('solution_steps', []))}")
            infos = engine.analyse(
                board,
                chess.engine.Limit(depth=args.depth),
                multipv=min(args.multipv, board.legal_moves.count()),
            )
            if isinstance(infos, dict):
                infos = [infos]
            for rank, info in enumerate(infos, start=1):
                score = describe_score(info["score"], board.turn)
                pv = info.get("pv", [])
                first = board.san(pv[0]) if pv else "(no move)"
                lines.append(f"  Candidate {rank}: {first} | score {score}")
                lines.append(f"    PV: {pv_to_san(board, pv, args.plies)}")
    finally:
        engine.quit()

    output = Path("endgame_focused_analysis.txt")
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nSaved report: {output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
