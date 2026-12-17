CHESSARENAX ACADEMY — ONE-PASS ENDGAME AUDIT

The updated app includes all 15 lessons. Lessons 1–3 have the integrated redesigns:
  1. Shouldering
  2. The Square Rule
  3. Outside Passed Pawn

To run the structural legality check (python-chess required):
  python validate_endgame.py

To run the complete Stockfish audit for ALL 15 lessons and every selectable line:
  python audit_all_endgame_lessons.py --stockfish "C:\\path\\to\\stockfish-windows-x86-64-universal.exe" --depth 20

The batch audit checks every authored SAN move, every variation, the starting position,
and every position before an authored move. It reports Stockfish MultiPV candidates
and flags authored moves outside the top three for review. A review flag is not by itself
proof of a mistake; evaluate the full line and strategic purpose.

The script writes endgame_all_lessons_audit.txt in the project folder. Send that single
report back for a full review. Do not publish a lesson solely because its moves are legal.

Important verification note:
Stockfish is not bundled with the app. Use the Stockfish 19 executable already installed
on your Windows computer. The included script will use that executable for the full audit.

Historical audit reports included in this project predate the current Lesson 1–3 redesign.
They are retained for reference and should not be treated as verification of the current data.
