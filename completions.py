"""Per-account completion checkboxes for endgame lessons and opening variations.

Items are stored as keys: "lesson:<number>" and "opening:<slug>:<variation index>".
A user can tick and untick items. Guests see the checkboxes but must sign in to save."""
import re
from flask import Blueprint, jsonify, request, session, abort
from auth_payment import _db

completions_bp = Blueprint("completions", __name__)

_COURSE_KEY = re.compile(r"^course:[a-z0-9-]{1,80}:[0-9]{1,2}$")
_course_keys = set()

_OPENING_KEY = re.compile(r"^opening:[a-z0-9-]{1,80}:[0-9]{1,2}$")
_LESSON_KEY = re.compile(r"^lesson:[0-9]{1,2}$")
_lesson_count = {"n": 0}
ENDGAME_LESSON_IDS = []
OPENING_VARIATION_TOTAL = 0
_opening_keys = set()


def configure(lesson_count, opening_keys):
    """Called once from app.py with the real lesson count and every valid opening variation key."""
    opening_keys = list(opening_keys)
    global ENDGAME_LESSON_IDS, OPENING_VARIATION_TOTAL
    _lesson_count["n"] = int(lesson_count)
    ENDGAME_LESSON_IDS = list(range(1, int(lesson_count) + 1))
    OPENING_VARIATION_TOTAL = len(list(opening_keys))
    _opening_keys.clear()
    _opening_keys.update(opening_keys)


def init_completions_db():
    with _db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS completions (
            user_id INTEGER NOT NULL,
            item_key TEXT NOT NULL,
            done_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (user_id, item_key)
        )""")


def configure_courses(keys):
    _course_keys.clear()
    _course_keys.update(keys)


def valid_key(key):
    if _COURSE_KEY.match(key):
        return key in _course_keys
    if _OPENING_KEY.match(key):
        return key in _opening_keys
    m = _LESSON_KEY.match(key)
    if m:
        return 1 <= int(key.split(":")[1]) <= _lesson_count["n"]
    return False


@completions_bp.get("/api/progress")
def get_progress():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"logged_in": False, "completed": []})
    with _db() as conn:
        rows = conn.execute("SELECT item_key FROM completions WHERE user_id = ? ORDER BY item_key", (user_id,)).fetchall()
    return jsonify({"logged_in": True, "completed": [r["item_key"] for r in rows]})


@completions_bp.post("/api/progress")
def set_progress():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Sign in to save your progress."}), 401
    sent = request.headers.get("X-CSRF-Token", "")
    saved = session.get("csrf_token", "")
    if not (sent and saved and sent == saved):
        abort(400, description="Progress could not be verified. Refresh the page and try again.")
    payload = request.get_json(silent=True) or {}
    key = str(payload.get("key", ""))
    done = bool(payload.get("done"))
    if not valid_key(key):
        return jsonify({"error": "Unknown item."}), 400
    with _db() as conn:
        if done:
            conn.execute("INSERT OR IGNORE INTO completions(user_id, item_key) VALUES(?, ?)", (user_id, key))
        else:
            conn.execute("DELETE FROM completions WHERE user_id = ? AND item_key = ?", (user_id, key))
    return jsonify({"ok": True, "key": key, "done": done})


def completion_counts(user_id):
    """Counts of completed items for one account, used on the account page."""
    with _db() as conn:
        rows = conn.execute(
            "SELECT item_key FROM completions WHERE user_id = ?", (user_id,)
        ).fetchall()
    lessons = sum(1 for r in rows if r["item_key"].startswith("lesson:"))
    openings = sum(1 for r in rows if r["item_key"].startswith("opening:"))
    return {"lessons": lessons, "openings": openings}
