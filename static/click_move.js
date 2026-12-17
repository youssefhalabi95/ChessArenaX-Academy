/*
 * Click-to-move for chessboard.js boards.
 * Adds "click a piece, then click its destination" on top of drag-and-drop.
 * Both input methods call the same handler, so the rules are checked once.
 *
 *   enableClickMoves({
 *     boardId: "board",
 *     getGame: function () { return game; },          // a chess.js instance
 *     canSelect: function (square, pieceCode) {...},  // may this piece be picked up now?
 *     tryMove: function (from, to) {...}              // returns true if the move was accepted
 *   });
 */
(function () {
  function enableClickMoves(options) {
    var root = document.getElementById(options.boardId);
    if (!root) return;
    var selected = null;

    function clearMarks() {
      root.querySelectorAll(".cm-selected, .cm-target").forEach(function (el) {
        el.classList.remove("cm-selected", "cm-target");
      });
      selected = null;
    }

    function squareEl(square) {
      return root.querySelector('[data-square="' + square + '"]');
    }

    function mark(square) {
      clearMarks();
      var game = options.getGame();
      var sqEl = squareEl(square);
      if (!sqEl) return;
      selected = square;
      sqEl.classList.add("cm-selected");
      var moves = game.moves({ square: square, verbose: true });
      moves.forEach(function (m) {
        var target = squareEl(m.to);
        if (target) target.classList.add("cm-target");
      });
    }

    // chessboard.js treats press-and-release on one square as a drop, so the browser
    // "click" event is not reliable here. Use pointer down/up instead: a press and
    // release on the same square with little movement counts as a click.
    var downAt = null;

    function squareOf(event) {
      var el = event.target && event.target.closest ? event.target.closest("[data-square]") : null;
      return el ? el.getAttribute("data-square") : null;
    }

    function handleSquare(square, sqEl) {
      if (selected) {
        if (square === selected) {
          clearMarks();
          return;
        }
        var accepted = options.tryMove(selected, square);
        if (accepted) {
          clearMarks();
          return;
        }
      }
      var pieceImg = sqEl.querySelector("img[data-piece]");
      if (pieceImg && options.canSelect(square, pieceImg.getAttribute("data-piece"))) {
        mark(square);
      } else {
        clearMarks();
      }
    }

    root.addEventListener("pointerdown", function (event) {
      var square = squareOf(event);
      downAt = square ? { square: square, x: event.clientX, y: event.clientY } : null;
    });

    // The release may land on a floating drag element, so find the square by position.
    function squareAtPoint(x, y) {
      var squares = root.querySelectorAll("[data-square]");
      for (var i = 0; i < squares.length; i++) {
        var r = squares[i].getBoundingClientRect();
        if (x >= r.left && x <= r.right && y >= r.top && y <= r.bottom) {
          return squares[i];
        }
      }
      return null;
    }

    document.addEventListener("pointerup", function (event) {
      var start = downAt;
      downAt = null;
      if (!start) return;
      if (Math.hypot(event.clientX - start.x, event.clientY - start.y) > 8) return;
      var sqEl = squareAtPoint(event.clientX, event.clientY);
      if (!sqEl || sqEl.getAttribute("data-square") !== start.square) return;
      handleSquare(start.square, sqEl);
    }, true);

    // Let other code clear the selection (e.g. after a reset).
    return { clear: clearMarks };
  }

  window.enableClickMoves = enableClickMoves;
})();
