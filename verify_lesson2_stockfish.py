"""Verify Endgame Mastery Lesson 2 with python-chess and local Stockfish 19.
Run from the project folder:
  python verify_lesson2_stockfish.py --stockfish "C:\\path\\to\\stockfish.exe" --depth 20
The script checks the FEN, every SAN move in both complete lines, promotion,
and engine principal variations at the start and before Black's defensive replies.
"""
import argparse
import chess
import chess.engine
from endgame_data import LESSONS


def check_line(fen, label, steps):
    board = chess.Board(fen)
    if not board.is_valid():
        raise SystemExit(f"INVALID starting position for {label}: {board.status()}")
    positions = [(f"{label}: starting position", board.copy())]
    print(f"\n[{label}] {board.fen()}")
    promoted = False
    for ply, step in enumerate(steps, 1):
        san = step["san"]
        if board.turn == chess.BLACK:
            positions.append((f"{label}: Black to move before {san}", board.copy()))
        try:
            move = board.parse_san(san)
        except ValueError as exc:
            raise SystemExit(f"ILLEGAL {label} ply {ply} ({san}): {exc}")
        board.push(move)
        print(f"{ply:02d}. {san:<7} {board.fen()}")
        if move.promotion == chess.QUEEN:
            promoted = True
    if not promoted:
        raise SystemExit(f"FAIL: {label} does not reach queen promotion")
    print(f"PASS: {label}: all moves legal and queen promotion reached")
    return positions


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stockfish", required=True)
    parser.add_argument("--depth", type=int, default=20)
    args = parser.parse_args()
    lesson = next(x for x in LESSONS if x["id"] == 2)
    variations = lesson.get("solution_variations", [])
    if len(variations) < 2:
        raise SystemExit("Lesson 2 must contain a main line and at least one alternative variation")
    positions = []
    for variation in variations:
        positions.extend(check_line(lesson["fen"], variation["label"], variation["steps"]))
    engine = chess.engine.SimpleEngine.popen_uci(args.stockfish)
    try:
        engine.configure({"Threads": 1, "Hash": 256})
        seen = set()
        for label, board in positions:
            key = (board.fen(), label.split(":")[0])
            if key in seen:
                continue
            seen.add(key)
            infos = engine.analyse(board, chess.engine.Limit(depth=args.depth), multipv=5)
            if not isinstance(infos, list):
                infos = [infos]
            print(f"\nENGINE {label} | depth {args.depth} | {board.fen()}")
            for index, info in enumerate(infos, 1):
                temp = board.copy()
                sans = []
                for move in info.get("pv", []):
                    sans.append(temp.san(move))
                    temp.push(move)
                print(f"  PV{index}: {info['score'].white()} | {' '.join(sans)}")
    finally:
        engine.quit()
    print("\nIMPORTANT: Review the engine's best defensive replies and evaluations before publishing.")


if __name__ == "__main__":
    main()
