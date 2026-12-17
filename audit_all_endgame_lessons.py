#!/usr/bin/env python3
"""Full-course legality and Stockfish audit for ChessArenaX Endgame Mastery.

Run from the project folder:
  python audit_all_endgame_lessons.py --stockfish "C:\\path\\to\\stockfish.exe" --depth 20

Audits every lesson and every selectable solution_variation (or solution_steps
when a lesson has no variations). It validates each SAN move, then analyses the
starting position and every position before an authored move. Engine moves
outside MultiPV are review flags, not automatic proof of an error.
"""
from __future__ import annotations
import argparse
import importlib
from pathlib import Path
import sys

try:
    import chess
    import chess.engine
except ImportError:
    print("ERROR: python-chess is not installed. Run: python -m pip install python-chess")
    raise SystemExit(1)


def get_lines(lesson):
    variations = lesson.get("solution_variations") or []
    if variations:
        return [(v.get("id", f"variation-{i}"), v.get("label", v.get("id", f"Variation {i}")),
                 v.get("steps", []), v.get("expected_terminal"))
                for i, v in enumerate(variations, 1)]
    return [("main", "Main line", lesson.get("solution_steps", []), None)]


def score_text(info, turn):
    score = info["score"].pov(turn)
    mate = score.mate()
    if mate is not None:
        return f"#{mate}" if mate > 0 else f"-#{abs(mate)}"
    cp = score.score()
    return f"{cp / 100:+.2f}" if cp is not None else "n/a"


def pv_text(board, pv, max_plies=8):
    temp = board.copy()
    out = []
    for move in (pv or [])[:max_plies]:
        if move not in temp.legal_moves:
            break
        out.append(temp.san(move))
        temp.push(move)
    return " ".join(out) or "(no PV)"


def main():
    parser = argparse.ArgumentParser(description="Audit all 15 ChessArenaX Endgame Mastery lessons and variations.")
    parser.add_argument("--stockfish", required=True, help="Full path to Stockfish executable")
    parser.add_argument("--depth", type=int, default=20, help="Stockfish depth (default: 20)")
    parser.add_argument("--multipv", type=int, default=3, help="Candidate moves at each checkpoint (default: 3)")
    parser.add_argument("--root-multipv", type=int, default=5, help="Candidate moves at lesson starts (default: 5)")
    parser.add_argument("--threads", type=int, default=1)
    parser.add_argument("--hash", type=int, default=256, dest="hash_mb")
    parser.add_argument("--output", default="endgame_all_lessons_audit.txt")
    parser.add_argument("--exclude", type=int, nargs="*", default=[])
    args = parser.parse_args()

    try:
        data = importlib.import_module("endgame_data")
        lessons = data.LESSONS
    except Exception as exc:
        print(f"ERROR: Cannot import LESSONS from endgame_data.py: {exc}")
        raise SystemExit(1)
    engine_path = Path(args.stockfish)
    if not engine_path.is_file():
        print(f"ERROR: Stockfish executable not found: {engine_path}")
        raise SystemExit(1)

    report = []
    errors = []
    review_flags = []
    checkpoints = {}  # FEN -> {board, root, authored moves}

    def out(message=""):
        print(message)
        report.append(message)

    targets = [l for l in lessons if l.get("id") not in set(args.exclude)]
    out("CHESSARENAX ACADEMY — COMPLETE ENDGAME LESSON AUDIT")
    out(f"Lessons in course: {len(lessons)} | Lessons audited: {len(targets)}")
    out(f"Stockfish depth: {args.depth} | Checkpoint MultiPV: {args.multipv} | Root MultiPV: {args.root_multipv}")
    out("Every selectable line is checked. Every authored move position is analysed once per unique FEN.")
    out("A move outside MultiPV is a REVIEW FLAG for human review, not an automatic error.")
    out("=" * 88)

    # First pass: validate course structure, visual cues, every FEN and every SAN line.
    if len(lessons) != 15:
        errors.append(f"Course should contain 15 lessons; found {len(lessons)}")
    if sum(int(m.get("count", 0)) for m in getattr(data, "MODULES", [])) != len(lessons):
        errors.append("Module counts do not match the number of lessons")
    seen_ids = set()
    for lesson in targets:
        lid, title = lesson.get("id", "?"), lesson.get("title", "Untitled")
        if lid in seen_ids:
            errors.append(f"Lesson {lid} {title}: duplicate lesson ID")
        seen_ids.add(lid)
        for field in ("objective", "lesson", "task", "strategic_idea", "best_move_summary",
                      "opponent_responses_and_alternatives", "conclusion", "sample_answer",
                      "sample_explanation", "solution_intro"):
            value = lesson.get(field)
            if not isinstance(value, str) or len(value.strip()) < 25:
                errors.append(f"Lesson {lid} {title}: missing/short {field}")
        cues = lesson.get("board_cues")
        if not isinstance(cues, dict):
            errors.append(f"Lesson {lid} {title}: board_cues must be an object")
        else:
            for square, kind in (cues.get("highlights") or {}).items():
                if not isinstance(square, str) or len(square) != 2 or square[0] not in "abcdefgh" or square[1] not in "12345678" or not isinstance(kind, str):
                    errors.append(f"Lesson {lid} {title}: invalid board highlight {square!r}")
            for arrow in (cues.get("arrows") or []):
                if (not isinstance(arrow, dict) or
                    any(not isinstance(arrow.get(k), str) or len(arrow[k]) != 2 or arrow[k][0] not in "abcdefgh" or arrow[k][1] not in "12345678" for k in ("from", "to"))):
                    errors.append(f"Lesson {lid} {title}: invalid board arrow {arrow!r}")
        try:
            start = chess.Board(lesson["fen"])
        except Exception as exc:
            errors.append(f"Lesson {lid} {title}: FEN parse error: {exc}")
            continue
        if not start.is_valid():
            errors.append(f"Lesson {lid} {title}: invalid FEN (status={start.status()})")
            continue
        if lesson.get("player", "w") != ("w" if start.turn else "b"):
            errors.append(f"Lesson {lid} {title}: player field does not match FEN side to move")

        lines = get_lines(lesson)
        if not lines or any(not steps for _, _, steps, _ in lines):
            errors.append(f"Lesson {lid} {title}: missing solution line or empty variation")
            continue
        required = lesson.get("required_first_move")
        if required:
            first = lines[0][2][0].get("san") if lines[0][2] else None
            if first != required:
                errors.append(f"Lesson {lid} {title}: required_first_move {required!r} does not match first model move {first!r}")

        for line_id, label, steps, expected_terminal in lines:
            board = start.copy()
            out_label = f"L{lid} [{line_id}] {label}"
            for ply, step in enumerate(steps, 1):
                if board.is_game_over(claim_draw=True):
                    errors.append(f"{out_label}: line continues after terminal position before ply {ply}")
                    break
                if not isinstance(step, dict) or not isinstance(step.get("san"), str):
                    errors.append(f"{out_label}: malformed step at ply {ply}")
                    break
                for field in ("purpose", "explanation"):
                    if not isinstance(step.get(field), str) or len(step[field].strip()) < 25:
                        errors.append(f"{out_label}: missing/short {field} at ply {ply}")
                fen = board.fen()
                item = checkpoints.setdefault(fen, {"board": board.copy(), "root": False, "moves": []})
                item["moves"].append((out_label, ply, step["san"], board.turn))
                try:
                    move = board.parse_san(step["san"])
                except Exception as exc:
                    errors.append(f"{out_label}: illegal SAN at ply {ply} ({step['san']}): {exc}")
                    break
                board.push(move)
            else:
                # Course-specific terminal examples.
                if expected_terminal == "stalemate" and not board.is_stalemate():
                    errors.append(f"{out_label}: expected stalemate terminal position")
                elif expected_terminal == "insufficient_material" and not board.is_insufficient_material():
                    errors.append(f"{out_label}: expected insufficient-material draw")
                elif expected_terminal == "promotion":
                    if not any("=" in st.get("san", "") for st in steps):
                        errors.append(f"{out_label}: expected a promotion demonstration")
                    elif board.piece_type_at(chess.H8) != chess.QUEEN or board.color_at(chess.H8) != chess.WHITE:
                        errors.append(f"{out_label}: expected a white queen on h8 after promotion")
                elif expected_terminal not in (None, "stalemate", "insufficient_material", "promotion"):
                    errors.append(f"{out_label}: unknown expected_terminal {expected_terminal!r}")
                if lid == 15 and not board.is_checkmate():
                    errors.append(f"{out_label}: Lesson 15 should finish in checkmate")
                if lid in (1, 2) and not any((st.get("san", "").find("=") >= 0) for st in steps):
                    errors.append(f"{out_label}: expected a promotion demonstration")

        root_fen = start.fen()
        checkpoints.setdefault(root_fen, {"board": start.copy(), "root": True, "moves": []})["root"] = True

    out(f"Static validation: {len(errors)} error(s) before engine analysis")
    for e in errors:
        out("ERROR: " + e)

    try:
        engine = chess.engine.SimpleEngine.popen_uci(str(engine_path))
    except Exception as exc:
        print(f"ERROR: Could not start Stockfish: {exc}")
        raise SystemExit(1)

    try:
        options = engine.options
        config = {}
        if "Threads" in options:
            config["Threads"] = args.threads
        if "Hash" in options:
            config["Hash"] = args.hash_mb
        if config:
            engine.configure(config)

        for index, (fen, item) in enumerate(checkpoints.items(), 1):
            board = item["board"]
            is_root = item["root"]
            mpv = args.root_multipv if is_root else args.multipv
            try:
                infos = engine.analyse(board, chess.engine.Limit(depth=args.depth), multipv=mpv)
                if not isinstance(infos, list):
                    infos = [infos]
            except Exception as exc:
                errors.append(f"Engine analysis failed for {fen}: {exc}")
                continue
            heading = "ROOT" if is_root else "CHECKPOINT"
            out(f"\n{heading} {index}/{len(checkpoints)} | {fen}")
            for rank, info in enumerate(infos, 1):
                pv = info.get("pv", [])
                first_move = board.san(pv[0]) if pv else "(none)"
                out(f"  PV{rank}: {first_move:<8} {score_text(info, board.turn):>7} | {pv_text(board, pv)}")
            if item["moves"]:
                legal_candidates = {info.get("pv", [None])[0] for info in infos if info.get("pv")}
                for line_label, ply, san, mover_turn in item["moves"]:
                    try:
                        authored = board.parse_san(san)
                    except Exception:
                        continue
                    if authored not in legal_candidates:
                        best = ", ".join(
                            f"{board.san(info['pv'][0])} ({score_text(info, board.turn)})"
                            for info in infos if info.get("pv")
                        ) or "none"
                        flag = f"{line_label} ply {ply}: authored {san}; engine top {len(infos)}: {best}"
                        review_flags.append(flag)
                        out("  REVIEW FLAG: " + flag)
    finally:
        engine.quit()

    out("\n" + "=" * 88)
    out("FINAL SUMMARY")
    out(f"Lessons audited: {len(targets)}")
    out(f"Selectable lines audited: {sum(len(get_lines(l)) for l in targets)}")
    out(f"Unique positions analysed: {len(checkpoints)}")
    out(f"Errors: {len(errors)}")
    out(f"Engine review flags: {len(review_flags)}")
    if review_flags:
        out("\nENGINE REVIEW FLAGS (not automatic proof of a mistake):")
        for flag in review_flags:
            out(" - " + flag)
    out("\nInterpretation:")
    out("- Legal SAN confirms move legality, not strategic correctness.")
    out("- An authored move outside MultiPV deserves human review; it may still be a sound teaching move.")
    out("- Review all critical defensive replies and promotion sequences before publishing.")
    out("- This report audits the model lines present in the current endgame_data.py.")

    output = Path(args.output)
    output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"\nFull report saved to: {output.resolve()}")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
