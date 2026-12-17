CHESSARENAX ACADEMY — PROMPT Y PHASE 1

This package introduces the first usable foundation for a connected learning experience.

NEW:
- learning_progress.py: unified learning event storage in chessarenax_accounts.sqlite3.
- /my-learning: daily mission and learning activity dashboard.
- /api/learning/event: CSRF-protected event recording endpoint.
- /api/learning/summary: summary endpoint.
- Guest activity is associated with a random session identifier.
- When a guest signs up or signs in in the same browser, recorded guest events are reassigned to that account.
- Activity hooks record tactical puzzle completion, opening variation completion, endgame lesson completion, and training-room visits.

DAILY MISSION:
- Solve one tactical puzzle.
- Complete one endgame lesson.
- Complete one opening variation.

IMPORTANT LIMITATIONS:
- This is Phase 1, not the full Prompt Y product.
- Mastery estimates, spaced-repetition scheduling, skill radar, game import, and AI coaching are not implemented yet.
- The mission currently uses completed-activity events as evidence; it does not yet assess whether a player has mastered a chess concept.
- Existing endgame completion in localStorage is preserved. The new server-side event record supplements it; it does not migrate historical localStorage records automatically.
- Guest progress transfer works only when the same browser session is retained through signup/login. It cannot automatically transfer guest activity from another browser or device.

DATABASE:
The learning_events table is created automatically at app startup in chessarenax_accounts.sqlite3. No new Python package is required.

TESTING:
Run the application with its existing environment variables (including SECRET_KEY and STOCKFISH_PATH if using Play Computer). Open /my-learning, complete each activity type, and verify that the dashboard updates. Sign up or sign in in the same browser to test guest-to-account transfer.
