
import chess
import chess.engine

STOCKFISH_PATH = (
    r"C:\Users\youss\OneDrive\Documentos\Youssef"
    r"\Chess Tools\stockfish\stockfish-windows-x86-64-universal.exe"
)

print("Starting Stockfish...")

engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)

try:
    board = chess.Board()

    print("\nStarting position:")
    print(board)

    print("\nAnalyzing position...")

    analysis = engine.analyse(
        board,
        chess.engine.Limit(time=2.0),
        multipv=3
    )

    for index, variation in enumerate(analysis, start=1):
        score = variation["score"].white()
        moves = variation["pv"]

        print(f"\nCandidate {index}")
        print("Evaluation:", score)
        print("Variation:", board.variation_san(moves))

finally:
    engine.quit()

print("\nStockfish integration successful!")
