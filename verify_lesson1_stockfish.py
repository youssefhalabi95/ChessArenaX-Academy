"""Validate ChessArenaX Lesson 1 with python-chess and a local Stockfish 19 binary.
Run from the project folder:
  python verify_lesson1_stockfish.py --stockfish "C:\\path\\to\\stockfish.exe" --depth 20
This checks SAN legality, complete promotion, and engine principal variations at key positions.
It prints engine recommendations; compare them with the authored defensive lines before publishing.
"""
import argparse
import chess
import chess.engine
from endgame_data import LESSONS


def play_line(fen, steps, label):
    board = chess.Board(fen)
    print(f"\\n[{label}] start: {board.fen()}")
    for ply, step in enumerate(steps, 1):
        san = step["san"]
        try:
            move = board.parse_san(san)
        except ValueError as exc:
            raise SystemExit(f"ILLEGAL {label} ply {ply} {san}: {exc}")
        board.push(move)
        print(f"{ply:02d}. {san:<7} {board.fen()}")
    promoted = any(m.promotion == chess.QUEEN for m in board.move_stack)
    if not promoted:
        raise SystemExit(f"FAIL: {label} did not reach queen promotion")
    print(f"PASS: {label} is legal and reaches promotion. Final: {board.fen()}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stockfish", required=True)
    parser.add_argument("--depth", type=int, default=20)
    args = parser.parse_args()
    lesson = next(x for x in LESSONS if x["id"] == 1)
    play_line(lesson["fen"], lesson["solution_steps"], "Main line")
    for variation in lesson.get("solution_variations", [])[1:]:
        play_line(lesson["fen"], variation["steps"], variation["label"])

    engine = chess.engine.SimpleEngine.popen_uci(args.stockfish)
    try:
        engine.configure({"Threads": 1, "Hash": 256})
        positions = [("Starting position", chess.Board(lesson["fen"]))]
        for label, steps in [("Main line", lesson["solution_steps"]), *[(v["label"], v["steps"]) for v in lesson.get("solution_variations", [])[1:]]]:
            board = chess.Board(lesson["fen"])
            for step in steps:
                if board.turn == chess.BLACK:
                    positions.append((f"{label}: Black to move before {step['san']}", board.copy()))
                board.push_san(step["san"])
        seen = set()
        for label, board in positions:
            key = (board.fen(), label.split(':')[0])
            if key in seen:
                continue
            seen.add(key)
            infos = engine.analyse(board, chess.engine.Limit(depth=args.depth), multipv=3)
            if not isinstance(infos, list): infos = [infos]
            print(f"\\nENGINE {label} | {board.fen()}")
            for i, info in enumerate(infos, 1):
                pv = info.get("pv", [])
                temp = board.copy()
                sans = []
                for move in pv:
                    sans.append(temp.san(move))
                    temp.push(move)
                print(f"  PV{i}: {info['score'].white()} | {' '.join(sans)}")
    finally:
        engine.quit()
    print("\\nNOTE: This report is the required local Stockfish check. Do not publish the lesson until the strongest black replies and all critical positions have been reviewed.")

if __name__ == "__main__":
    main()
