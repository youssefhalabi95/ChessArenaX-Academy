"""Focused Stockfish review for ChessArenaX Academy Lesson 4.

Checks (1) White's best replies after 1.Ke6 Kf8, and (2) the remaining
moves of the currently authored 1.Ke6 b5 2.Kd6 b4 3.Kc5 b3 line.
This script is read-only: it does not edit endgame_data.py.

Run from the project folder:
  python audit_lesson4_branches.py --stockfish "C:\\path\\to\\stockfish.exe" --depth 18
"""
from __future__ import annotations
import argparse
from pathlib import Path
import chess
import chess.engine
from endgame_data import LESSONS


def score_text(score: chess.engine.PovScore, pov: chess.Color) -> str:
    s = score.pov(pov)
    if s.is_mate():
        n = s.mate()
        if n is None:
            return "mate (distance unknown)"
        return f"mate in {n}" if n > 0 else f"mated in {abs(n)}"
    cp = s.score()
    return "unknown" if cp is None else f"{cp / 100:+.2f}"


def pv_text(board: chess.Board, pv: list[chess.Move], max_plies: int = 10) -> str:
    temp = board.copy()
    san_moves = []
    for move in pv[:max_plies]:
        if move not in temp.legal_moves:
            break
        san_moves.append(temp.san(move))
        temp.push(move)
    return " ".join(san_moves) if san_moves else "(no PV returned)"


def analyse_top(engine: chess.engine.SimpleEngine, board: chess.Board, depth: int, multipv: int, label: str) -> None:
    pov = board.turn
    side = "White" if pov == chess.WHITE else "Black"
    print(f"\n{label} — {side} to move")
    print(f"FEN: {board.fen()}")
    infos = engine.analyse(board, chess.engine.Limit(depth=depth), multipv=multipv)
    for i, info in enumerate(infos, 1):
        move = info.get("pv", [None])[0]
        if move is None:
            continue
        print(f"  {i}. {board.san(move):<8} {score_text(info['score'], pov):>12} | PV: {pv_text(board, info.get('pv', []))}")


def analyse_selected_move(engine: chess.engine.SimpleEngine, board: chess.Board, san: str, depth: int, label: str) -> bool:
    try:
        move = board.parse_san(san)
    except ValueError:
        print(f"ERROR: {san!r} is illegal at {label}. FEN: {board.fen()}")
        return False
    pov = board.turn
    info = engine.analyse(board, chess.engine.Limit(depth=depth), root_moves=[move])
    print(f"{label}: {san} | mover-perspective eval {score_text(info['score'], pov)} | PV: {pv_text(board, info.get('pv', []))}")
    board.push(move)
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stockfish", required=True, help="Full path to Stockfish executable")
    ap.add_argument("--depth", type=int, default=18)
    ap.add_argument("--multipv", type=int, default=5)
    args = ap.parse_args()
    exe = Path(args.stockfish).expanduser()
    if not exe.is_file():
        raise SystemExit(f"Stockfish executable not found: {exe}")
    lesson = next((x for x in LESSONS if x.get("id") == 4), None)
    if lesson is None:
        raise SystemExit("Lesson id 4 not found in endgame_data.LESSONS")

    engine = chess.engine.SimpleEngine.popen_uci(str(exe))
    try:
        print("LESSON 4 — BRANCH AND CONTINUATION AUDIT")
        print(f"Title: {lesson.get('title', 'Untitled')} | Depth: {args.depth} | MultiPV: {args.multipv}")
        print("Scores are from the side-to-move perspective. Finite-depth engine estimates are not proof.\n")

        # Branch A: investigate the stronger defensive try 1...Kf8.
        branch = chess.Board(lesson["fen"])
        if not analyse_selected_move(engine, branch, "Ke6", args.depth, "Branch A / White 1"):
            return 2
        if not analyse_selected_move(engine, branch, "Kf8", args.depth, "Branch A / Black 1...Kf8"):
            return 2
        analyse_top(engine, branch, args.depth, args.multipv, "Branch A / White's candidate replies after 1.Ke6 Kf8")

        # Branch B: verify the unreviewed tail of the authored line.
        line = chess.Board(lesson["fen"])
        authored = [step.get("san", "") for step in lesson.get("solution_steps", [])]
        # The first six plies have already been inspected. Replay them, then
        # compare the remaining prescribed moves and show best alternatives.
        for idx, san in enumerate(authored[:6], start=1):
            try:
                line.push_san(san)
            except ValueError:
                print(f"ERROR: authored move {idx} ({san!r}) is illegal while replaying line.")
                return 2
        print("\nBRANCH B — REMAINING AUTHORED LINE AFTER 1.Ke6 b5 2.Kd6 b4 3.Kc5 b3")
        for idx, san in enumerate(authored[6:], start=7):
            analyse_top(engine, line, args.depth, args.multipv, f"Before authored ply {idx} ({san})")
            if not analyse_selected_move(engine, line, san, args.depth, f"Authored ply {idx}"):
                return 2
            if line.is_game_over():
                print(f"Line became terminal: {line.result()}")
                break
        print("\nCompleted. Share the full output before changing the lesson data.")
    finally:
        engine.quit()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
