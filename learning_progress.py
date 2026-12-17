"""ChessArenaX unified learning progress: account-linked and guest-friendly."""
from __future__ import annotations
import sqlite3, uuid, hmac
from datetime import date
from pathlib import Path
from functools import wraps
from flask import Blueprint, jsonify, render_template, request, session, abort

learning_bp = Blueprint('learning', __name__)
DB_PATH = Path(__file__).resolve().parent / 'chessarenax_accounts.sqlite3'
ALLOWED_MODULES = {'openings', 'tactics', 'endgames', 'academy'}
ALLOWED_EVENTS = {'module_visit', 'opening_variation_completed', 'puzzle_solved', 'lesson_completed', 'mission_task_completed'}


def _connect():
    conn = sqlite3.connect(DB_PATH, timeout=15)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys=ON')
    return conn


def init_learning_db():
    with _connect() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS learning_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_key TEXT NOT NULL,
            module TEXT NOT NULL,
            event_type TEXT NOT NULL,
            item_id TEXT NOT NULL DEFAULT '',
            concept TEXT NOT NULL DEFAULT '',
            outcome TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )''')
        conn.execute('CREATE INDEX IF NOT EXISTS idx_learning_owner_date ON learning_events(owner_key, created_at)')


def ensure_guest_id():
    if not session.get('guest_id'):
        session['guest_id'] = uuid.uuid4().hex
    return session['guest_id']


def owner_key():
    user_id = session.get('user_id')
    return f'user:{int(user_id)}' if user_id else f'guest:{ensure_guest_id()}'


def merge_guest_progress(user_id, guest_id):
    if not guest_id:
        return
    with _connect() as conn:
        conn.execute('UPDATE learning_events SET owner_key=? WHERE owner_key=?',
                     (f'user:{int(user_id)}', f'guest:{guest_id}'))


def _csrf_valid():
    sent = request.headers.get('X-CSRF-Token', '')
    saved = session.get('csrf_token', '')
    return bool(sent and saved and hmac.compare_digest(sent, saved))


def _mission(owner):
    today = date.today().isoformat()
    with _connect() as conn:
        rows = conn.execute("SELECT module,event_type,COUNT(*) n FROM learning_events WHERE owner_key=? AND date(created_at)=? GROUP BY module,event_type", (owner, today)).fetchall()
    counts = {(r['module'], r['event_type']): r['n'] for r in rows}
    tasks = [
        {'id':'tactics', 'title':'Solve one tactical puzzle', 'detail':'Practice calculation and pattern recognition.', 'href':'/tactics', 'done':counts.get(('tactics','puzzle_solved'),0)>0},
        {'id':'endgames', 'title':'Complete one endgame lesson', 'detail':'Build a practical endgame technique.', 'href':'/endgame', 'done':counts.get(('endgames','lesson_completed'),0)>0},
        {'id':'openings', 'title':'Complete one opening variation', 'detail':'Reinforce a line and its ideas.', 'href':'/openings', 'done':counts.get(('openings','opening_variation_completed'),0)>0},
    ]
    total_events = conn.execute('SELECT COUNT(*) n FROM learning_events WHERE owner_key=?', (owner,)).fetchone()['n']
    modules = conn.execute('SELECT module, COUNT(*) n FROM learning_events WHERE owner_key=? GROUP BY module', (owner,)).fetchall()
    recent = conn.execute('SELECT module,event_type,item_id,concept,created_at FROM learning_events WHERE owner_key=? ORDER BY id DESC LIMIT 8', (owner,)).fetchall()
    return {'date':today, 'tasks':tasks, 'completed':sum(t['done'] for t in tasks), 'total':len(tasks),
            'total_events':total_events, 'module_counts':{r['module']:r['n'] for r in modules}, 'recent': [dict(r) for r in recent]}


@learning_bp.get('/my-learning')
def my_learning():
    owner = owner_key()
    return render_template('learning_dashboard.html', data=_mission(owner), is_guest=not bool(session.get('user_id')))


@learning_bp.get('/api/learning/summary')
def learning_summary():
    return jsonify(_mission(owner_key()))


@learning_bp.post('/api/learning/event')
def learning_event():
    if not _csrf_valid():
        abort(400, description='Learning event could not be verified. Refresh the page and try again.')
    payload = request.get_json(silent=True) or {}
    module = str(payload.get('module','')).lower()
    event_type = str(payload.get('event_type','')).lower()
    if module not in ALLOWED_MODULES or event_type not in ALLOWED_EVENTS:
        return jsonify({'error':'Unsupported learning event.'}), 400
    item_id = str(payload.get('item_id',''))[:100]
    concept = str(payload.get('concept',''))[:160]
    outcome = str(payload.get('outcome',''))[:80]
    with _connect() as conn:
        conn.execute('''INSERT INTO learning_events(owner_key,module,event_type,item_id,concept,outcome)
                        VALUES(?,?,?,?,?,?)''', (owner_key(),module,event_type,item_id,concept,outcome))
    return jsonify({'ok':True, 'summary':_mission(owner_key())})
