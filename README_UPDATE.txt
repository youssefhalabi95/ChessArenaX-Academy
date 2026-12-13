CHESSARENAX ACADEMY - UPDATE NOTES
==================================

HOW TO REPLACE YOUR FOLDER
1. Stop the web app (PythonAnywhere: Web tab > Reload is enough after copying).
2. Back up your current folder.
3. Copy the files from this folder over yours.
4. KEEP your own databases. Do NOT overwrite:
     chessarenax_accounts.sqlite3
     strategy_progress.sqlite3
   (This package does not contain them.)
5. Reload the web app.

NEW FILES
- move_explainer.py        plain-language move explanations for Openings and Tactics
- puzzles_curated.json     88 engine-verified tactical puzzles, loaded offline
                           (the app no longer needs the network to serve puzzles)

CHANGED FILES
- app.py                   opening lines explained move by move; tactics explanations;
                           curated puzzle loading with fallback to the old network source
- endgame_room.py          safer Stockfish handling: clear error messages, timeouts,
                           one automatic engine restart, JSON error codes
                           (no HTML 500 pages); new route GET /api/endgame/engine-status
- endgame_data.py          lessons 1-14 cleaned of developer notes; lesson 15 rebuilt as
                           Queen-and-King checkmate from a central king; lesson count is
                           derived from the data
- static/endgame.js        computer-move requests time out after 30 seconds with a message
- templates/tactics.html   board now matches the Openings page (same board, pieces, size)

REQUIREMENTS / SETTINGS
- SECRET_KEY               set as an environment variable (never in code)
- STOCKFISH_PATH           path to the Stockfish binary on the server
                           (PythonAnywhere: install a Linux Stockfish binary and set this path)
- Check the engine:  GET /api/endgame/engine-status  -> {"available": true, ...}

WHAT WAS TESTED HERE
- All 15 endgame lessons replayed with python-chess: every main and defensive line is legal.
- All 60 opening variations: legal.
- All 88 tactical puzzles: verified with Stockfish 16 (depth 14-18).
- Flask routes: /, /openings, /tactics, /endgame, opening pages, /api/status,
  /api/puzzle, /api/solution, /api/endgame/engine-status all return 200.
- Browser (headless Chrome): tactics board solved 3 puzzles by dragging, wrong moves
  rejected with the board unchanged; Play Computer replied at beginner, intermediate
  and advanced levels.

KNOWN LIMITS
- The brief asks for Stockfish 19. This package was verified with Stockfish 16.
  The code works with either version.
- Some lesson alternatives differ from the engine's preferred move; see the audit notes.
- Piece images and CDN libraries were not checked visually in this environment.
