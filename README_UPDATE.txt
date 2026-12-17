CHESSARENAX ACADEMY - UPDATE NOTES (Y2 build)
=============================================

HOW TO REPLACE YOUR FOLDER
1. Back up your current folder.
2. Copy everything from this package over your folder.
3. KEEP your own databases. Do NOT overwrite:
     chessarenax_accounts.sqlite3
     strategy_progress.sqlite3
   The new tables (completions, ratings, match_queue, play_games) are created
   automatically the first time the app starts. Existing accounts keep working.
4. Reload the web app (PythonAnywhere: Web tab > Reload).

WHAT IS NEW
- Room tabs at the top of every page: Academy, Openings, Tactics, Endgames, Play,
  My Progress, Account.
- Back links fixed: "← All Openings" and the tactics/endgame home links now go to
  their own room, not the academy homepage.
- Click-to-move as well as drag: click a piece, then click its square. Legal squares
  are marked. Works on opening practice, tactics, endgame boards and the Play board.
- Opening variations: 14 lines were extended until one side has a clear advantage;
  the other 46 keep their engine-checked lines (longer than before). Every move has a
  concept sentence and, where the engine was checked, a sentence saying whether the
  move is its top choice or how many pawns it gives up.
- Accounts: tick and untick completed endgame lessons and opening variations. Signed-in
  users keep this across devices; guests see the boxes but must sign in to save.
- My account page shows completed counts and purchase history.
- Play room:
    * Play the computer: Beginner, Intermediate or Advanced, as White or Black.
      Computer games do not change ratings.
    * Play another player: signed-in users are matched with someone within 200 rating
      points. Everyone starts at 1200. Ratings use Elo (K = 32), and only finished
      player games change them. Every move is checked on the server.

FILES ADDED
- completions.py, play_room.py, move_explainer.py (updated), templates/_rooms_nav.html,
  templates/play.html, static/click_move.js, static/click_move.css, static/progress.js,
  opening_engine_notes.json (engine comments for every opening move).

REQUIREMENTS (unchanged)
- SECRET_KEY set as an environment variable.
- STOCKFISH_PATH set to the Stockfish binary (needed for the computer opponent and the
  endgame engine). Check /api/endgame/engine-status.

WHAT WAS TESTED HERE
- Flask: every page returns 200. Signup, sign in, progress save/untick, invalid keys
  rejected, invalid CSRF rejected, guests cannot save.
- Play: two accounts matched, illegal and out-of-turn moves refused, a stranger cannot
  read a game, resign updates ratings (1200 -> 1216 / 1184).
- Browser (headless Chrome, Stockfish 16): opening practice move by click, tactics
  puzzle solved by clicks, computer game move by click with a computer reply,
  no JavaScript errors on any page.
- All 60 opening variations replay legally; all 15 endgame lessons still replay legally.

KNOWN LIMITS
- 46 opening lines are still roughly equal at the end. Under best play at this
  engine depth they do not reach a clear advantage; they were not forced into one.
- Explanations are generated from the board and checked by Stockfish. They are not
  written by a human coach.
- Play has no clocks, draw offers or takebacks. A player who leaves a game can
  resign from the Play page when they return.
- Endgame board click-to-move was checked for JavaScript errors but not played through
  in the browser.
- CDN libraries and piece images could not be loaded in the test sandbox, so the
  board look was checked only with the same libraries from npm.

=== COURSE: "Calculation with forcing moves" (new) ===
- Courses tab in the second-level menu, at /courses.
- Lesson 1 is free. Lessons 2 to 8 are unlocked by a paid course order.
- Exercises are engine-verified puzzles. Play the solver's moves on the board
  (drag or click). The opponent's reply is played for you. "Show answer"
  shows the full line with a short explanation for each move.
- Lesson ticks are saved to the account, like the opening and endgame ticks.

To turn on course payments on PythonAnywhere:
1. In Lemon Squeezy, create a product "Calculation with forcing moves" (one-time
   payment). Copy its variant ID.
2. In the PythonAnywhere Web tab, add the environment variable
   LEMONSQUEEZY_COURSE_VARIANT_ID with that ID (or set it in your WSGI file,
   next to STOCKFISH_PATH).
3. Reload the web app.
4. Lemon Squeezy must send order webhooks to /webhooks/lemonsqueezy (already set up
   for the Strategy Lab). The webhook now accepts both variant IDs.


=== COURSE SWITCH (COURSES_ENABLED) ===
Courses are hidden by default. Courses tab and all course pages return 404 unless
the server environment has COURSES_ENABLED=1.
- To test: add os.environ['COURSES_ENABLED'] = '1' to the WSGI file, then Reload.
- To hide again: set it to '0' (or delete the line), then Reload.
