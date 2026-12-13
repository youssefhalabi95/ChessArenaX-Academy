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

    # Opening-style remarks only apply while many pieces are still on the board.
    opening_like = len(board.piece_map()) >= 24 and board.fullmove_number <= 12
    home_rank = 0 if mover == chess.WHITE else 7
    if opening_like and piece_type in (chess.KNIGHT, chess.BISHOP) \
            and not board.is_capture(move) and chess.square_rank(move.from_square) == home_rank:
        facts.append("develops a minor piece from its back rank")
    elif opening_like and piece_type == chess.PAWN and move.to_square in EXTENDED_CENTRE \
            and not board.is_capture(move):
        facts.append("takes space in the centre")
    elif opening_like and piece_type == chess.QUEEN and not board.is_capture(move) \
            and chess.square_rank(move.from_square) == home_rank and board.fullmove_number <= 4:
        facts.append("brings the queen out early, which can invite attacks")

    if not facts:
        facts.append(
            f"moves from {chess.square_name(move.from_square)} to {chess.square_name(move.to_square)}"
        )

    return f"the {_name(piece_type)} " + _join(facts) + "."


def explain_opening_line(sans: list[str]) -> list[dict]:
    """Explain every move of an opening line from the standard start position.

    Returns one dict per SAN move: the SAN, its ply number, and a sentence that
    names the side and move number, followed by the factual description.
    """
    board = chess.Board()
    out = []
    for ply, san in enumerate(sans):
        move = board.parse_san(san)
        side = _side(board.turn)
        move_number = board.fullmove_number
        factual = describe_move(board, move)
        board.push(move)
        label = f"{move_number}." if side == "White" else f"{move_number}..."
        out.append({
            "san": san,
            "ply": ply + 1,
            "explanation": f"{side} {label} {san}: {factual}",
        })
    return out
