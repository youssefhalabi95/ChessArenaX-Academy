/* Exercises for a course lesson. Each exercise is a verified line: moves[0] is the
   solver's move, the solver plays even indexes, and the opponent's replies are played
   automatically. Requires chess.js, chessboard.js, click_move.js and progress.js. */
(function () {
  var data = window.COURSE_LESSON || { exercises: [] };
  var exercises = data.exercises;
  var statusEl = document.getElementById("ex-status");
  var promptEl = document.getElementById("ex-prompt");
  var metaEl = document.getElementById("ex-meta");
  var stepsEl = document.getElementById("ex-steps");
  var nextBtn = document.getElementById("ex-next");
  var hintBtn = document.getElementById("ex-hint");
  var showBtn = document.getElementById("ex-show");

  var index = 0;
  var game = null;
  var board = null;
  var ply = 0;
  var busy = false;
  var solved = false;
  var solverColor = "w";
  var timer = null;

  function setStatus(text, kind) {
    statusEl.textContent = text;
    statusEl.className = kind || "";
  }

  function current() { return exercises[index]; }

  function clearHighlights() {
    document.querySelectorAll("#board [data-square]").forEach(function (el) { el.classList.remove("hl"); });
  }

  function refresh() {
    board.position(game.fen(), false);
  }

  function showSteps() {
    var ex = current();
    stepsEl.innerHTML = "";
    ex.steps.forEach(function (s) {
      var li = document.createElement("li");
      var label = document.createElement("span");
      label.className = "label";
      label.textContent = s.label + " — " + s.san + ": ";
      li.appendChild(label);
      li.appendChild(document.createTextNode(s.text));
      stepsEl.appendChild(li);
    });
    stepsEl.hidden = false;
  }

  function finishExercise(message) {
    solved = true;
    busy = false;
    setStatus(message, "good");
    showSteps();
    nextBtn.hidden = index >= exercises.length - 1;
    nextBtn.textContent = index >= exercises.length - 1 ? "All exercises done" : "Next exercise";
    nextBtn.disabled = index >= exercises.length - 1;
    hintBtn.disabled = true;
    showBtn.disabled = true;
    metaEl.textContent = "Exercise " + (index + 1) + " of " + exercises.length + " — solved";
  }

  function playReplyIfNeeded() {
    var ex = current();
    if (ply >= ex.moves.length) {
      finishExercise("Solved. Read the explanation below.");
      return;
    }
    if (ply % 2 === 1) {
      busy = true;
      timer = setTimeout(function () {
        var uci = ex.moves[ply];
        game.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci.slice(4) || undefined });
        ply += 1;
        refresh();
        busy = false;
        if (ply >= ex.moves.length) {
          finishExercise("Solved. Read the explanation below.");
        } else {
          setStatus("Your turn. Keep going.");
        }
      }, 600);
    }
  }

  function loadExercise(i) {
    if (timer) clearTimeout(timer);
    index = i;
    var ex = current();
    game = new Chess(ex.fen);
    ply = 0;
    busy = false;
    solved = false;
    solverColor = game.turn();
    board.orientation(solverColor === "w" ? "white" : "black");
    refresh();
    clearHighlights();
    stepsEl.hidden = true;
    stepsEl.innerHTML = "";
    nextBtn.hidden = true;
    hintBtn.disabled = false;
    showBtn.disabled = false;
    promptEl.textContent = ex.prompt;
    metaEl.textContent = "Exercise " + (i + 1) + " of " + exercises.length;
    setStatus("Play the best move. Drag a piece, or click it and then click its square.");
  }

  function userMove(from, to) {
    if (busy || solved || !game) return false;
    var ex = current();
    var expected = ex.moves[ply];
    if (game.turn() !== solverColor) return false;
    if (from + to !== expected.slice(0, 4)) {
      setStatus("Not quite. Look again at the position.", "bad");
      return false;
    }
    var moved = game.move({ from: from, to: to, promotion: expected.slice(4) || "q" });
    if (!moved) return false;
    ply += 1;
    refresh();
    clearHighlights();
    setStatus("Correct.", "good");
    playReplyIfNeeded();
    return true;
  }

  function canSelect(square, pieceCode) {
    return !busy && !solved && game && game.turn() === solverColor && pieceCode.charAt(0) === solverColor;
  }

  function playAllRemaining() {
    var ex = current();
    if (timer) clearTimeout(timer);
    busy = false;
    while (ply < ex.moves.length) {
      var uci = ex.moves[ply];
      game.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), promotion: uci.slice(4) || undefined });
      ply += 1;
    }
    refresh();
    finishExercise("Here is the full line.");
  }

  function init() {
    if (!exercises.length) {
      promptEl.textContent = "No exercises in this lesson.";
      hintBtn.hidden = showBtn.hidden = true;
      return;
    }
    board = Chessboard("board", {
      position: "start",
      draggable: true,
      onDragStart: function (source, piece) { return canSelect(source, piece); },
      onDrop: function (source, target) {
        if (source === target) return "snapback";
        return userMove(source, target) ? undefined : "snapback";
      },
      onSnapEnd: function () { board.position(game.fen(), false); },
      pieceTheme: "https://chessboardjs.com/img/chesspieces/wikipedia/{piece}.png"
    });

    enableClickMoves({
      boardId: "board",
      getGame: function () { return game; },
      canSelect: canSelect,
      tryMove: userMove
    });

    hintBtn.addEventListener("click", function () {
      if (solved || busy) return;
      var uci = current().moves[ply];
      clearHighlights();
      var el = document.querySelector('#board [data-square="' + uci.slice(0, 2) + '"]');
      if (el) el.classList.add("hl");
      setStatus("Hint: the highlighted piece has the move.");
    });

    showBtn.addEventListener("click", playAllRemaining);

    nextBtn.addEventListener("click", function () {
      if (index < exercises.length - 1) loadExercise(index + 1);
    });

    loadExercise(0);

    if (window.renderCompletionBox) {
      window.renderCompletionBox(
        document.getElementById("completionSlot"),
        data.key,
        "I have completed this lesson"
      );
    }
    window.addEventListener("resize", function () { board.resize(); });
  }

  init();
})();
