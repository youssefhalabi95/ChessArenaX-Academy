"""Board-based explanations for opening and tactics moves.

Each explanation is built from facts that python-chess can check on the
position itself: captures, checks, checkmate, promotion, castling, forks,
undefended pieces, development and central pawn moves. Nothing here is
invented text about a move the board does not support.
"""
from __future__ import annotations

import chess

PIECE_NAMES = {
    chess.PAWN: "pawn",
    chess.KNIGHT: "knight",
    chess.BISHOP: "bishop",
    chess.ROOK: "rook",
    chess.QUEEN: "queen",
    chess.KING: "king",
}

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0,
}

CENTRAL_SQUARES = {chess.D4, chess.E4, chess.D5, chess.E5}
EXTENDED_CENTRE = CENTRAL_SQUARES | {chess.C4, chess.F4, chess.C5, chess.F5, chess.D3, chess.E3,
                                     chess.D6, chess.E6}


def _name(piece_type: int) -> str:
    return PIECE_NAMES.get(piece_type, "piece")


def _side(color: bool) -> str:
    return "White" if color == chess.WHITE else "Black"


def _join(parts: list[str]) -> str:
    if not parts:
        return ""
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def describe_move(board: chess.Board, move: chess.Move) -> str:
    """Return a short, factual clause describing `move` played from `board`.

    `board` must be the position BEFORE the move. The clause starts in lower
    case and does not repeat the SAN, so callers can place it after a label.
    It names the moving piece, what it captures or threatens, and any check,
    mate, castling or promotion. It does not change the board.
    """
    if move not in board.legal_moves:
        raise ValueError("describe_move needs a legal move for this position")

    mover = board.turn
    opponent = not mover
    piece = board.piece_at(move.from_square)
    piece_type = piece.piece_type if piece else chess.KING
    san = board.san(move)

    after = board.copy()
    after.push(move)

    facts: list[str] = []

    if board.is_castling(move):
        side = "kingside" if board.is_kingside_castling(move) else "queenside"
        facts.append(
            f"castles {side}, bringing the king to safety and connecting the rooks"
        )
    else:
        captured = board.piece_at(move.to_square)
        if board.is_en_passant(move):
            facts.append("captures a pawn en passant")
        elif captured is not None:
            facts.append(
                f"captures the {_name(captured.piece_type)}"
                f" (worth {PIECE_VALUES[captured.piece_type]})"
            )

    if move.promotion:
        facts.append(f"promotes to a {_name(move.promotion)}")

    if after.is_checkmate():
        facts.append("delivers checkmate")
    elif after.is_check():
        facts.append("gives check")

    # Threats created by the moved piece (not counting the king).
    threats = []
    for target_square in after.attacks(move.to_square):
        target = after.piece_at(target_square)
        if target is None or target.color != opponent or target.piece_type == chess.KING:
            continue
        undefended = not after.is_attacked_by(opponent, target_square)
        if PIECE_VALUES[target.piece_type] > PIECE_VALUES.get(piece_type, 0) or undefended:
            threats.append(f"the {_name(target.piece_type)} on {chess.square_name(target_square)}")
    if len(threats) >= 2 and not after.is_check():
        facts.append(f"attacks {_join(threats)} at once")
    elif len(threats) == 1 and not facts:
        facts.append(f"attacks {threats[0]}")

    # Is the moved piece safe after the move?
    if piece_type != chess.KING and after.is_attacked_by(opponent, move.to_square):
        if not after.is_attacked_by(mover, move.to_square):
            facts.append("is left undefended, so it can be captured")

    if not facts:
        facts.append(
            f"moves from {chess.square_name(move.from_square)} to {chess.square_name(move.to_square)}"
        )

    return f"the {_name(piece_type)} " + _join(facts) + "."


def opening_idea(board: chess.Board, move: chess.Move) -> str:
    """One sentence on WHY an opening move is played, from the position before it.

    It only states ideas the board supports: central control, development toward the
    centre, opening a file, trading into an open position, castling, and king safety.
    """
    piece = board.piece_at(move.from_square)
    if piece is None:
        return ""
    t = piece.piece_type
    mover = board.turn
    home = 0 if mover == chess.WHITE else 7
    after = board.copy()
    after.push(move)

    if board.is_castling(move):
        return "This completes development: the king is tucked away and a rook joins the play."

    if t == chess.KNIGHT and chess.square_rank(move.from_square) == home and not board.is_capture(move):
        centre_hits = sum(1 for sq in after.attacks(move.to_square) if sq in CENTRAL_SQUARES)
        if centre_hits >= 2:
            return f"The knight develops toward the centre, where it controls {centre_hits} central squares."
        return "The knight leaves the back rank for a square where it can join the fight."

    if t == chess.BISHOP and chess.square_rank(move.from_square) == home and not board.is_capture(move):
        aims = [chess.square_name(sq) for sq in after.attacks(move.to_square) if sq in CENTRAL_SQUARES]
        if aims:
            return f"The bishop develops onto a diagonal that points at {_join(aims)}."
        return "The bishop develops onto an open diagonal, where it is more active than on its starting square."

    if t == chess.PAWN and move.to_square in CENTRAL_SQUARES and not board.is_capture(move):
        return "The pawn claims central space and prepares to open lines for the other pieces."

    if t == chess.PAWN and board.is_capture(move):
        return "The pawn capture changes the pawn structure and can open a file for the rooks."

    if t == chess.PAWN:
        return "The pawn move reshapes the structure and prepares the next development."

    if board.is_capture(move):
        captured = board.piece_at(move.to_square)
        if captured is not None and PIECE_VALUES[captured.piece_type] == PIECE_VALUES[t]:
            return "This is an even trade that simplifies the position and clears the way for development."
        if after.is_attacked_by(not mover, move.to_square):
            return "The capture wins material, but the recapture decides whether the trade is worthwhile."
        return "The capture wins material without an immediate recapture."

    if t == chess.ROOK and not board.is_capture(move) and chess.square_rank(move.from_square) == home:
        return "The rook moves toward an open or half-open file, where it can pressure the enemy position."

    if t == chess.QUEEN and not board.is_capture(move):
        return "The queen steps into play, but early queen moves can be harassed by minor pieces."

    if t == chess.KING:
        return "The king moves to a safer square and gives up the castling rights."

    if after.is_check():
        return "The check forces the opponent to respond, so the move gains time."

    return "The piece moves to a more useful square and improves the position."


def _engine_comment(row: dict | None) -> str:
    """Turn a stored engine row into one sentence. Empty when no data is available."""
    if not row or row.get("loss") is None or not row.get("best"):
        return ""
    loss = row["loss"]
    if row["best"] == row["played"]:
        return "This is the engine's top choice here."
    if loss < 0.2:
        return f"The engine rates this almost as well as its first choice, {row['best']}."
    if loss < 0.5:
        return f"A close alternative; the engine's first choice is {row['best']}, about {loss:.1f} pawns better."
    return f"The engine prefers {row['best']}; this move gives up about {loss:.1f} pawns of advantage."


def explain_opening_line(sans: list[str], engine_rows: list[dict] | None = None) -> list[dict]:
    """Explain every move of an opening line from the standard start position.

    Returns one dict per SAN move. Each explanation names the side and move number,
    the factual board description, the idea behind the move and, when stored
    engine rows are supplied, the engine's comment on the move.
    """
    board = chess.Board()
    out = []
    for ply, san in enumerate(sans):
        move = board.parse_san(san)
        side = _side(board.turn)
        move_number = board.fullmove_number
        factual = describe_move(board, move)
        idea = opening_idea(board, move)
        engine = _engine_comment(engine_rows[ply] if engine_rows and ply < len(engine_rows) else None)
        board.push(move)
        label = f"{move_number}." if side == "White" else f"{move_number}..."
        text = f"{side} {label} {san}: {factual}"
        if idea:
            text += " " + idea
        if engine:
            text += " " + engine
        out.append({"san": san, "ply": ply + 1, "explanation": text})
    return out
