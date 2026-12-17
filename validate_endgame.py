"""Validate all ChessArenaX Endgame Mastery positions, lines and variations.
Run from the project root: python validate_endgame.py
Requires python-chess (listed in requirements.txt).
"""
from __future__ import annotations
import re
import chess
from endgame_data import LESSONS, MODULES
SQUARE_RE = re.compile(r"^[a-h][1-8]$")


def lines_for(lesson):
    variations = lesson.get("solution_variations") or []
    if variations:
        return [(v.get("label", v.get("id", "Variation")), v.get("steps", []), v.get("expected_terminal")) for v in variations]
    return [("Main line", lesson.get("solution_steps", []), None)]


def main():
    errors, warnings = [], []
    if len(LESSONS) != 15:
        errors.append(f"Expected 15 lessons; found {len(LESSONS)}.")
    if sum(int(m.get("count", 0)) for m in MODULES) != len(LESSONS):
        errors.append("Module lesson counts do not match the number of lessons.")
    seen = set()
    total_lines = 0
    for lesson in LESSONS:
        lid, title = lesson.get("id", "?"), lesson.get("title", "untitled")
        label = f"Lesson {lid} ({title})"
        if lid in seen: errors.append(f"{label}: duplicate ID.")
        seen.add(lid)
        for field in ("objective", "lesson", "task", "strategic_idea", "best_move_summary", "opponent_responses_and_alternatives", "conclusion", "sample_answer", "sample_explanation", "solution_intro"):
            if not isinstance(lesson.get(field), str) or len(lesson[field].strip()) < 25:
                errors.append(f"{label}: missing/short {field}.")
        try: start = chess.Board(lesson["fen"])
        except Exception as exc:
            errors.append(f"{label}: FEN parse error: {exc}"); continue
        if not start.is_valid():
            errors.append(f"{label}: invalid FEN (status={start.status()})."); continue
        expected = lesson.get("player", "w")
        if expected not in ("w", "b") or start.turn != (expected == "w"):
            errors.append(f"{label}: player field does not match FEN side to move.")
        cues = lesson.get("board_cues")
        if not isinstance(cues, dict): errors.append(f"{label}: board_cues must be an object.")
        else:
            for sq, kind in (cues.get("highlights") or {}).items():
                if not isinstance(sq, str) or not SQUARE_RE.fullmatch(sq) or not isinstance(kind, str):
                    errors.append(f"{label}: invalid highlight {sq!r}.")
            for arrow in cues.get("arrows") or []:
                if not isinstance(arrow, dict) or not SQUARE_RE.fullmatch(str(arrow.get("from", ""))) or not SQUARE_RE.fullmatch(str(arrow.get("to", ""))):
                    errors.append(f"{label}: invalid arrow {arrow!r}.")
        variations = lesson.get("solution_variations") or []
        if variations:
            ids = [v.get("id") for v in variations]
            if len(ids) != len(set(ids)) or any(not x for x in ids):
                errors.append(f"{label}: variation IDs must be unique and non-empty.")
        for line_label, steps, expected_terminal in lines_for(lesson):
            total_lines += 1
            if not isinstance(steps, list) or not steps:
                errors.append(f"{label} {line_label}: empty model line."); continue
            board = start.copy()
            for ply, step in enumerate(steps, 1):
                if board.is_game_over(claim_draw=True):
                    errors.append(f"{label} {line_label}: continues after terminal position before ply {ply}."); break
                if not isinstance(step, dict):
                    errors.append(f"{label} {line_label}: malformed step {ply}."); break
                san = step.get("san")
                if not isinstance(san, str) or not san.strip():
                    errors.append(f"{label} {line_label}: missing SAN at ply {ply}."); break
                for field in ("purpose", "explanation"):
                    if not isinstance(step.get(field), str) or len(step[field].strip()) < 25:
                        errors.append(f"{label} {line_label}: missing/short {field} at ply {ply}.")
                try: move = board.parse_san(san)
                except Exception as exc:
                    errors.append(f"{label} {line_label}: illegal SAN at ply {ply} ({san}): {exc}"); break
                board.push(move)
            else:
                if expected_terminal == "stalemate" and not board.is_stalemate():
                    errors.append(f"{label} {line_label}: expected stalemate.")
                elif expected_terminal == "insufficient_material" and not board.is_insufficient_material():
                    errors.append(f"{label} {line_label}: expected insufficient-material draw.")
                elif expected_terminal == "promotion":
                    if not any("=" in st.get("san", "") for st in steps):
                        errors.append(f"{label} {line_label}: expected a promotion demonstration.")
                    elif board.piece_type_at(chess.H8) != chess.QUEEN or board.color_at(chess.H8) != chess.WHITE:
                        errors.append(f"{label} {line_label}: expected a white queen on h8 after promotion.")
                elif expected_terminal not in (None, "stalemate", "insufficient_material", "promotion"):
                    errors.append(f"{label} {line_label}: unknown expected_terminal {expected_terminal!r}.")
                if lid == 15 and not board.is_checkmate(): errors.append(f"{label} {line_label}: expected checkmate.")
        required = lesson.get("required_first_move")
        if required and lines_for(lesson)[0][1][0].get("san") != required:
            errors.append(f"{label}: required_first_move does not match the first model move.")
    print(f"Lessons checked: {len(LESSONS)}")
    print(f"Selectable lines checked: {total_lines}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    for e in errors: print("ERROR:", e)
    for w in warnings: print("WARNING:", w)
    if errors: return 1
    print("PASS: FENs, all selectable SAN lines, text fields, variations and visual cues passed structural validation.")
    print("NOTE: This does not prove strategic accuracy; run audit_all_endgame_lessons.py with Stockfish 19.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
