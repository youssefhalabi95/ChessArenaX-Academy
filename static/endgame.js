(() => {
  'use strict';

  const $ = (id) => document.getElementById(id);
  let lessons = [];
  let currentLesson = null;
  let guidedGame = new Chess();
  let computerGame = new Chess();
  let guidedBoard = null;
  let computerBoard = null;
  let completed = new Set();
  let humanColor = 'w';
  let playerColor = 'w';
  let computerColor = 'b';
  let computerBusy = false;
  let computerLastError = '';
  let guidedBusy = false;
  let solutionMode = false;
  let solutionFrames = [];
  let selectedVariationId = "main";
  let requiredFirstMoveCorrect = false;
  let solutionIndex = 0;
  let solutionTimer = null;
  let cuesEnabled = true;
  let computerRequestId = 0;
  let guidedRequestId = 0;

  try {
    completed = new Set(JSON.parse(localStorage.getItem('chessarenax_endgame_completed') || '[]').map(Number));
  } catch (_) {
    completed = new Set();
  }

  function setStatus(id, message, kind) {
    const el = $(id);
    if (!el) return;
    el.textContent = message;
    el.classList.toggle('status-good', kind === 'good');
    el.classList.toggle('status-bad', kind === 'bad');
  }

  function stopSolutionTimer() {
    if (solutionTimer) {
      window.clearInterval(solutionTimer);
      solutionTimer = null;
    }
    const playBtn = $('solutionPlayButton');
    if (playBtn) playBtn.textContent = 'Auto-play';
  }

  function selectedDifficulty() {
    return $('computerLevel').value;
  }

  function buildChessJsMove(moveData) {
    if (!moveData || typeof moveData !== 'object') return null;
    const obj = { from: moveData.from, to: moveData.to };
    if (moveData.promotion) obj.promotion = moveData.promotion;
    return obj;
  }

  function squareToCoords(square, orientation) {
    if (!square || !/^[a-h][1-8]$/.test(square)) return null;
    const fileIdx = square.charCodeAt(0) - 97;
    const rankIdx = Number(square[1]) - 1;
    const col = orientation === 'black' ? 7 - fileIdx : fileIdx;
    const row = orientation === 'black' ? rankIdx : 7 - rankIdx;
    return {
      x: (col + 0.5) * 100,
      y: (row + 0.5) * 100,
    };
  }

  function clearBoardVisuals() {
    document.querySelectorAll('#chessBoard .square-55d63').forEach((el) => {
      el.classList.remove('cue-key', 'cue-target', 'cue-warn', 'cue-zone', 'cue-king', 'cue-enemy');
    });
    const svg = $('guidedOverlaySvg');
    if (svg) svg.innerHTML = '';
  }

  function renderBoardVisuals(highlights, arrows) {
    clearBoardVisuals();
    if (!cuesEnabled) return;

    const orientation = guidedBoard && typeof guidedBoard.orientation === 'function'
      ? guidedBoard.orientation()
      : 'white';

    if (highlights && typeof highlights === 'object') {
      Object.entries(highlights).forEach(([sq, cls]) => {
        const sqEl = document.querySelector(`#chessBoard .square-${sq}`);
        if (sqEl && cls) sqEl.classList.add(cls);
      });
    }

    const svg = $('guidedOverlaySvg');
    if (!svg || !Array.isArray(arrows) || !arrows.length) return;

    const defs = document.createElementNS('http://www.w3.org/2000/svg', 'defs');
    arrows.forEach((arr, idx) => {
      const fromPt = squareToCoords(arr.from, orientation);
      const toPt = squareToCoords(arr.to, orientation);
      if (!fromPt || !toPt) return;

      const color = arr.color || '#16834a';
      const markerId = `arrow-head-${idx}`;
      const marker = document.createElementNS('http://www.w3.org/2000/svg', 'marker');
      marker.setAttribute('id', markerId);
      marker.setAttribute('markerWidth', '7');
      marker.setAttribute('markerHeight', '7');
      marker.setAttribute('refX', '5.2');
      marker.setAttribute('refY', '3.5');
      marker.setAttribute('orient', 'auto');
      const poly = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
      poly.setAttribute('points', '0 0, 7 3.5, 0 7');
      poly.setAttribute('fill', color);
      marker.appendChild(poly);
      defs.appendChild(marker);

      const dx = toPt.x - fromPt.x;
      const dy = toPt.y - fromPt.y;
      const len = Math.hypot(dx, dy) || 1;
      const trimStart = Math.min(22, len * 0.25);
      const trimEnd = Math.min(26, len * 0.28);
      const x1 = fromPt.x + (dx / len) * trimStart;
      const y1 = fromPt.y + (dy / len) * trimStart;
      const x2 = toPt.x - (dx / len) * trimEnd;
      const y2 = toPt.y - (dy / len) * trimEnd;

      const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
      line.setAttribute('x1', x1.toFixed(1));
      line.setAttribute('y1', y1.toFixed(1));
      line.setAttribute('x2', x2.toFixed(1));
      line.setAttribute('y2', y2.toFixed(1));
      line.setAttribute('stroke', color);
      line.setAttribute('stroke-width', '10');
      line.setAttribute('stroke-linecap', 'round');
      line.setAttribute('opacity', '0.88');
      line.setAttribute('marker-end', `url(#${markerId})`);
      svg.appendChild(line);
    });

    if (defs.childNodes.length) {
      svg.insertBefore(defs, svg.firstChild);
    }
  }

  function renderLessonList() {
    document.querySelectorAll('.lesson-list').forEach((el) => { el.innerHTML = ''; });
    lessons.forEach((lesson) => {
      const container = Array.from(document.querySelectorAll('.lesson-list'))
        .find((el) => el.dataset.module === lesson.module);
      if (!container) return;
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'lesson-button' + (completed.has(Number(lesson.id)) ? ' done' : '');
      button.dataset.lessonId = lesson.id;
      const title = document.createElement('span');
      title.textContent = `${lesson.id}. ${lesson.title}`;
      const level = document.createElement('span');
      level.textContent = lesson.level;
      button.append(title, level);
      button.addEventListener('click', () => loadLesson(lesson.id));
      container.appendChild(button);
    });
    $('completedCount').textContent = `${completed.size}/${lessons.length} completed`;
  }

  function syncSolutionButtons(hasSteps) {
    $('startSolutionButton').classList.toggle('hidden', solutionMode);
    $('startSolutionButton').disabled = !hasSteps;
    $('solutionPrevButton').classList.toggle('hidden', !solutionMode);
    $('solutionPlayButton').classList.toggle('hidden', !solutionMode);
    $('solutionNextButton').classList.toggle('hidden', !solutionMode);
    $('returnToExerciseButton').classList.toggle('hidden', !solutionMode);

    if (solutionMode && solutionFrames.length) {
      $('solutionPrevButton').disabled = solutionIndex <= 0;
      $('solutionNextButton').disabled = solutionIndex >= solutionFrames.length - 1;
      $('solutionPlayButton').disabled = solutionIndex >= solutionFrames.length - 1;
    }
  }

  function activeSolutionVariation(lesson) {
    const variations = Array.isArray(lesson.solution_variations) ? lesson.solution_variations : [];
    return variations.find((item) => item.id === selectedVariationId) || variations[0] || null;
  }

  function activeSolutionSteps(lesson) {
    const variation = activeSolutionVariation(lesson);
    return variation && Array.isArray(variation.steps) ? variation.steps : (Array.isArray(lesson.solution_steps) ? lesson.solution_steps : []);
  }

  function populateSolutionVariations(lesson) {
    const wrap = $('solutionVariationWrap');
    const select = $('solutionVariationSelect');
    const variations = Array.isArray(lesson.solution_variations) ? lesson.solution_variations : [];
    if (!wrap || !select) return;
    select.innerHTML = '';
    variations.forEach((variation) => {
      const option = document.createElement('option');
      option.value = variation.id;
      option.textContent = variation.label || variation.id;
      select.appendChild(option);
    });
    selectedVariationId = variations.length ? variations[0].id : 'main';
    select.value = selectedVariationId;
    wrap.classList.toggle('hidden', variations.length < 2);
  }

  function renderAttemptInboardState(lesson) {
    const steps = activeSolutionSteps(lesson);
    const variation = activeSolutionVariation(lesson);
    const hasSteps = steps.length > 0;
    $('boardModeBadge').textContent = 'Attempt mode';
    $('inboardMoveLabel').textContent = `${lesson.id}. ${lesson.title} — Your turn`;
    $('solutionCounter').textContent = hasSteps ? `Line: ${steps.length} plies` : '';
    $('inboardPurposeText').textContent = lesson.strategic_idea || lesson.objective;
    $('solutionStepText').textContent = hasSteps
      ? ((variation && variation.intro) || lesson.solution_intro || 'Play your move on the board or switch to “Study model line” for a walkthrough.')
      : (lesson.sample_explanation || '');
    syncSolutionButtons(hasSteps);
    const cues = lesson.board_cues || {};
    renderBoardVisuals(cues.highlights || {}, cues.arrows || []);
  }

  function renderLessonCheckbox(lesson) {
    const slot = $('completionSlot');
    if (!slot || !window.renderCompletionBox) return;
    window.renderCompletionBox(slot, 'lesson:' + lesson.id, 'Completed', {
      guard: (wanted) => (!wanted || !lesson.required_first_move || requiredFirstMoveCorrect)
        ? null
        : `Play the required first move 1.${lesson.required_first_move}! before marking this lesson complete.`,
      onChange: (done) => {
        if (done) completed.add(Number(lesson.id)); else completed.delete(Number(lesson.id));
        try { localStorage.setItem('chessarenax_endgame_completed', JSON.stringify(Array.from(completed))); } catch (_) {}
        if (done && window.trackLearningEvent) window.trackLearningEvent('lesson_completed', {module:'endgames', item_id:String(lesson.id), concept:lesson.title || 'Endgame lesson'});
        renderLessonList();
      }
    });
  }

  function syncAccountCompletions() {
    if (!window.loadCompletions) return;
    window.loadCompletions().then((state) => {
      if (!state.loggedIn) return;
      completed = new Set(state.done
        .filter((key) => key.startsWith('lesson:'))
        .map((key) => Number(key.split(':')[1])));
      renderLessonList();
    });
  }

  function loadLesson(id) {
    const lesson = lessons.find((item) => Number(item.id) === Number(id));
    if (!lesson) return;
    stopSolutionTimer();
    solutionMode = false;
    solutionFrames = [];
    solutionIndex = 0;
    guidedRequestId++;
    guidedBusy = false;
    currentLesson = lesson;
    requiredFirstMoveCorrect = false;
    renderLessonCheckbox(lesson);
    populateSolutionVariations(lesson);
    humanColor = lesson.player === 'b' ? 'b' : 'w';
    computerColor = humanColor === 'w' ? 'b' : 'w';

    try {
      guidedGame = new Chess(lesson.fen);
    } catch (_) {
      setStatus('boardStatus', 'This lesson position could not be loaded.', 'bad');
      return;
    }

    $('lessonModule').textContent = lesson.module;
    $('lessonLevel').textContent = lesson.level + (humanColor === 'b' ? ' · Play as Black' : ' · Play as White');
    $('lessonTitle').textContent = `${lesson.id}. ${lesson.title}`;
    $('lessonObjective').textContent = lesson.objective;
    $('lessonText').textContent = lesson.lesson;
    $('lessonStrategicIdea').textContent = lesson.strategic_idea || lesson.objective;
    $('lessonBestMove').textContent = lesson.best_move_summary || lesson.sample_answer;
    $('lessonAlternatives').textContent = lesson.opponent_responses_and_alternatives || lesson.sample_explanation;
    $('lessonConclusion').textContent = lesson.conclusion || lesson.sample_explanation;
    $('lessonTask').textContent = lesson.task;

    document.querySelectorAll('.lesson-button').forEach((button) => {
      button.classList.toggle('active', Number(button.dataset.lessonId) === Number(lesson.id));
    });

    guidedBoard.orientation(humanColor === 'w' ? 'white' : 'black');
    guidedBoard.position(guidedGame.fen(), false);
    $('undoButton').disabled = false;
    renderAttemptInboardState(lesson);
    updateGuidedStatus();
    if (guidedGame.turn() !== humanColor && !guidedGame.game_over()) {
      requestGuidedOpponentMove();
    }
  }

  function updateGuidedStatus(message) {
    if (message) return setStatus('boardStatus', message);
    if (solutionMode) return setStatus('boardStatus', 'Model walkthrough — step or auto-play inside the board');
    if (guidedBusy) return setStatus('boardStatus', 'Opponent is thinking…');
    if (guidedGame.game_over()) {
      return setStatus('boardStatus', guidedGame.in_checkmate() ? 'Checkmate' : guidedGame.in_stalemate() ? 'Draw by stalemate' : 'Game over');
    }
    setStatus(
      'boardStatus',
      guidedGame.turn() === humanColor
        ? `Your turn — ${humanColor === 'w' ? 'White' : 'Black'}`
        : 'Opponent to move'
    );
  }

  function guidedDragStart(source, piece) {
    if (solutionMode || guidedBusy || guidedGame.game_over()) return false;
    return piece[0] === humanColor && guidedGame.turn() === humanColor;
  }

  function guidedDrop(source, target) {
    if (source === target) return "snapback";
    if (solutionMode || guidedBusy) return 'snapback';
    const move = guidedGame.move({ from: source, to: target, promotion: 'q' });
    if (!move) return 'snapback';
    if (currentLesson && currentLesson.required_first_move && guidedGame.history().length === 1 && move.san !== currentLesson.required_first_move) {
      guidedGame.undo();
      setStatus('boardStatus', `Not the required first move. Try 1.${currentLesson.required_first_move}!`, 'bad');
      return 'snapback';
    }
    if (currentLesson && currentLesson.required_first_move && guidedGame.history().length === 1) requiredFirstMoveCorrect = true;
    guidedBoard.position(guidedGame.fen(), false);
    clearBoardVisuals();
    if (!guidedGame.game_over() && guidedGame.turn() !== humanColor) {
      requestGuidedOpponentMove();
    } else {
      updateGuidedStatus();
    }
    return undefined;
  }

  async function requestGuidedOpponentMove() {
    if (guidedBusy || guidedGame.game_over() || guidedGame.turn() === humanColor) return;
    const requestId = ++guidedRequestId;
    const lessonId = currentLesson ? currentLesson.id : null;
    guidedBusy = true;
    updateGuidedStatus();
    try {
      const data = await fetchComputerMove(guidedGame.fen(), 'intermediate');
      if (requestId !== guidedRequestId || !currentLesson || currentLesson.id !== lessonId || solutionMode) return;
      const moveObj = buildChessJsMove(data.move) || data.san;
      const move = guidedGame.move(moveObj);
      if (!move) throw new Error('The opponent returned an invalid move.');
      guidedBoard.position(guidedGame.fen(), false);
    } catch (error) {
      if (requestId === guidedRequestId && !solutionMode) {
        setStatus('boardStatus', `${error.message} Reset the lesson to try again.`, 'bad');
      }
    } finally {
      if (requestId === guidedRequestId) {
        guidedBusy = false;
        updateGuidedStatus();
      }
    }
  }

  function buildSolutionFrames() {
    if (!currentLesson) return false;
    const steps = activeSolutionSteps(currentLesson);
    const variation = activeSolutionVariation(currentLesson);
    if (!steps.length) return false;
    const game = new Chess(currentLesson.fen);
    const startCues = currentLesson.board_cues || {};
    const frames = [{
      fen: game.fen(),
      san: 'Starting position',
      purpose: currentLesson.sample_answer ? 'Complete model answer' : (currentLesson.strategic_idea || 'Look at the starting position and key squares.'),
      explanation: (variation && variation.intro) || currentLesson.solution_intro || currentLesson.sample_answer || 'Study the starting position before the first move.',
      highlights: startCues.highlights || {},
      arrows: startCues.arrows || [],
    }];

    for (const step of steps) {
      if (!step || typeof step.san !== 'string' || !step.san.trim() || typeof step.explanation !== 'string' || !step.explanation.trim()) {
        setStatus('boardStatus', 'A model-line step is missing its move or explanation.', 'bad');
        return false;
      }
      const move = game.move(step.san);
      if (!move) {
        setStatus('boardStatus', `The model line contains an illegal move: ${step.san}.`, 'bad');
        return false;
      }
      frames.push({
        fen: game.fen(),
        san: move.san,
        purpose: step.purpose || 'Play the planned move.',
        explanation: step.explanation,
        highlights: step.highlights || {},
        arrows: step.arrows || [],
      });
    }
    solutionFrames = frames;
    return true;
  }

  function showSolutionFrame(index) {
    if (!solutionFrames.length || !currentLesson) return;
    solutionIndex = Math.max(0, Math.min(index, solutionFrames.length - 1));
    const frame = solutionFrames[solutionIndex];
    solutionMode = true;
    guidedBoard.position(frame.fen, true);
    $('boardModeBadge').textContent = 'Model walkthrough';
    $('inboardMoveLabel').textContent = solutionIndex === 0
      ? 'Starting position'
      : `Step ${solutionIndex}: ${frame.san}`;
    $('inboardPurposeText').textContent = `Goal: ${frame.purpose}`;
    $('solutionStepText').textContent = frame.explanation;
    $('solutionCounter').textContent = `${solutionIndex}/${solutionFrames.length - 1}`;
    $('undoButton').disabled = true;
    syncSolutionButtons(true);
    renderBoardVisuals(frame.highlights, frame.arrows);
    updateGuidedStatus();
  }

  function startSolution() {
    guidedRequestId++;
    guidedBusy = false;
    stopSolutionTimer();
    if (!buildSolutionFrames()) return;
    showSolutionFrame(0);
  }

  function returnToExercise() {
    stopSolutionTimer();
    solutionMode = false;
    guidedRequestId++;
    guidedBusy = false;
    $('undoButton').disabled = false;
    guidedBoard.position(guidedGame.fen(), false);
    if (currentLesson) renderAttemptInboardState(currentLesson);
    updateGuidedStatus();
    if (currentLesson && guidedGame.turn() !== humanColor && !guidedGame.game_over()) {
      requestGuidedOpponentMove();
    }
  }

  function computerDragStart(source, piece) {
    if (computerBusy || computerGame.game_over()) return false;
    return piece[0] === playerColor && computerGame.turn() === playerColor;
  }

  function computerDrop(source, target) {
    if (source === target) return 'snapback';
    if (computerBusy || computerGame.game_over() || computerGame.turn() !== playerColor) return 'snapback';
    const move = computerGame.move({ from: source, to: target, promotion: 'q' });
    if (!move) return 'snapback';
    computerLastError = '';
    computerBoard.position(computerGame.fen(), false);
    renderMoveList();
    updateComputerStatus();
    if (!computerGame.game_over() && computerGame.turn() !== playerColor) {
      requestComputerMove();
    }
    return undefined;
  }

  function updateComputerStatus(message) {
    if (message) return setStatus('computerStatus', message);
    if (computerBusy) return setStatus('computerStatus', 'Computer thinking…');
    if (computerLastError) return setStatus('computerStatus', computerLastError, 'bad');
    if (computerGame.game_over()) {
      const result = computerGame.in_checkmate()
        ? 'Checkmate'
        : computerGame.in_stalemate()
          ? 'Draw by stalemate'
          : 'Game over';
      return setStatus('computerStatus', result, 'good');
    }
    setStatus('computerStatus', computerGame.turn() === playerColor ? 'Your turn' : 'Computer to move');
  }

  function renderMoveList() {
    const list = $('moveList');
    list.innerHTML = '';
    const history = computerGame.history();
    for (let i = 0; i < history.length; i += 2) {
      const item = document.createElement('li');
      item.textContent = `${history[i]}${history[i + 1] ? '   ' + history[i + 1] : ''}`;
      list.appendChild(item);
    }
  }

  // Asks the server for the computer's reply. A timeout guarantees that the
  // board never stays on "thinking" forever if the server stops responding.
  async function fetchComputerMove(fen, difficulty) {
    const controller = new AbortController();
    const timer = window.setTimeout(() => controller.abort(), 30000);
    try {
      const response = await fetch('/api/endgame/computer-move', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ fen, difficulty }),
        signal: controller.signal,
      });
      const data = await response.json().catch(() => ({
        error: `The server returned an unreadable response (HTTP ${response.status}).`,
      }));
      if (!response.ok) throw new Error(data.error || `Computer move failed (HTTP ${response.status}).`);
      return data;
    } catch (error) {
      if (error.name === 'AbortError') {
        throw new Error('The computer took too long to reply.');
      }
      throw error;
    } finally {
      window.clearTimeout(timer);
    }
  }

  async function requestComputerMove() {
    if (computerBusy || computerGame.game_over() || computerGame.turn() === playerColor) return;
    const requestId = ++computerRequestId;
    computerBusy = true;
    updateComputerStatus();
    try {
      const data = await fetchComputerMove(computerGame.fen(), selectedDifficulty());
      if (requestId !== computerRequestId) return;
      const moveObj = buildChessJsMove(data.move) || data.san;
      if (!moveObj) throw new Error('The computer response did not contain a move.');
      const move = computerGame.move(moveObj);
      if (!move) throw new Error('The computer returned an illegal move.');
      computerLastError = '';
      computerBoard.position(computerGame.fen(), false);
      renderMoveList();
    } catch (error) {
      if (requestId === computerRequestId) {
        computerLastError = `${error.message} Select New game to retry.`;
        setStatus('computerStatus', computerLastError, 'bad');
      }
    } finally {
      if (requestId === computerRequestId) {
        computerBusy = false;
        if (computerLastError) setStatus('computerStatus', computerLastError, 'bad');
        else updateComputerStatus();
      }
    }
  }

  function startComputerGame() {
    computerRequestId++;
    computerBusy = false;
    computerLastError = '';
    playerColor = $('playerColor').value;
    computerColor = playerColor === 'w' ? 'b' : 'w';
    computerGame = new Chess();
    computerBoard.orientation(playerColor === 'w' ? 'white' : 'black');
    computerBoard.position('start', false);
    renderMoveList();
    updateComputerStatus();
    if (playerColor === 'b') requestComputerMove();
  }

  function switchMode(mode) {
    const guided = mode === 'guided';
    $('guidedPanel').classList.toggle('hidden', !guided);
    $('computerPanel').classList.toggle('hidden', guided);
    $('guidedModeButton').classList.toggle('active', guided);
    $('computerModeButton').classList.toggle('active', !guided);
    if (guided) {
      guidedBoard.resize();
      if (solutionMode && solutionFrames[solutionIndex]) {
        renderBoardVisuals(solutionFrames[solutionIndex].highlights, solutionFrames[solutionIndex].arrows);
      } else if (currentLesson && currentLesson.board_cues) {
        renderBoardVisuals(currentLesson.board_cues.highlights || {}, currentLesson.board_cues.arrows || []);
      }
    } else {
      stopSolutionTimer();
      computerBoard.resize();
    }
  }

  $('guidedModeButton').addEventListener('click', () => switchMode('guided'));
  $('computerModeButton').addEventListener('click', () => switchMode('computer'));
  $('toggleCuesButton').addEventListener('click', () => {
    cuesEnabled = !cuesEnabled;
    $('toggleCuesButton').textContent = `Visual cues: ${cuesEnabled ? 'On' : 'Off'}`;
    if (solutionMode && solutionFrames[solutionIndex]) {
      renderBoardVisuals(solutionFrames[solutionIndex].highlights, solutionFrames[solutionIndex].arrows);
    } else if (currentLesson && currentLesson.board_cues) {
      renderBoardVisuals(currentLesson.board_cues.highlights || {}, currentLesson.board_cues.arrows || []);
    }
  });

  $('resetLessonButton').addEventListener('click', () => {
    if (currentLesson) loadLesson(currentLesson.id);
  });

  $('undoButton').addEventListener('click', () => {
    if (guidedBusy || solutionMode) return;
    if (guidedGame.history().length) guidedGame.undo();
    if (guidedGame.history().length && guidedGame.turn() !== humanColor) guidedGame.undo();
    if (currentLesson && currentLesson.required_first_move) {
      requiredFirstMoveCorrect = guidedGame.history().length > 0 && guidedGame.history()[0] === currentLesson.required_first_move;
    }
    guidedBoard.position(guidedGame.fen(), false);
    if (currentLesson && currentLesson.board_cues) {
      renderBoardVisuals(currentLesson.board_cues.highlights || {}, currentLesson.board_cues.arrows || []);
    }
    updateGuidedStatus();
  });


  // Reset all completed lessons and update the library immediately.
  const resetAllProgressButton = $('resetAllProgressButton');

  if (resetAllProgressButton) {
    resetAllProgressButton.addEventListener('click', () => {
      if (completed.size === 0) {
        window.alert('All lessons are already marked incomplete.');
        return;
      }

      const confirmed = window.confirm(
        `Reset all ${completed.size} completed lesson(s)? This will mark every lesson as incomplete.`
      );

      if (!confirmed) return;

      try {
        localStorage.setItem('chessarenax_endgame_completed', '[]');
        completed.clear();
        renderLessonList();
        setStatus(
          'boardStatus',
          'All lesson progress has been reset. Every lesson is now incomplete.',
          'good'
        );
      } catch (error) {
        setStatus(
          'boardStatus',
          'Progress could not be saved in this browser. Please check browser storage settings.',
          'bad'
        );
      }
    });
  }

  if ($('solutionVariationSelect')) {
    $('solutionVariationSelect').addEventListener('change', () => {
      stopSolutionTimer();
      selectedVariationId = $('solutionVariationSelect').value;
      solutionFrames = [];
      solutionIndex = 0;
      if (solutionMode) startSolution();
      else if (currentLesson) renderAttemptInboardState(currentLesson);
    });
  }

  $('startSolutionButton').addEventListener('click', startSolution);

  $('solutionPrevButton').addEventListener('click', () => {
    stopSolutionTimer();
    showSolutionFrame(solutionIndex - 1);
  });

  $('solutionNextButton').addEventListener('click', () => {
    stopSolutionTimer();
    showSolutionFrame(solutionIndex + 1);
  });

  $('solutionPlayButton').addEventListener('click', () => {
    if (solutionTimer) {
      stopSolutionTimer();
      return;
    }
    if (!solutionFrames.length && !buildSolutionFrames()) return;
    if (!solutionMode) showSolutionFrame(0);
    if (solutionIndex >= solutionFrames.length - 1) return;
    $('solutionPlayButton').textContent = 'Pause';
    solutionTimer = window.setInterval(() => {
      if (solutionIndex >= solutionFrames.length - 1) {
        stopSolutionTimer();
        return;
      }
      showSolutionFrame(solutionIndex + 1);
    }, 1800);
  });

  $('returnToExerciseButton').addEventListener('click', returnToExercise);
  $('newGameButton').addEventListener('click', startComputerGame);
  $('playerColor').addEventListener('change', startComputerGame);

  $('computerLevel').addEventListener('change', () => {
    if (computerGame.history().length) {
      setStatus('computerStatus', 'The new level applies to the computer’s next move.');
    }
  });

  $('computerUndoButton').addEventListener('click', () => {
    if (computerBusy) return;
    if (computerGame.history().length) computerGame.undo();
    if (computerGame.history().length && computerGame.turn() !== playerColor) computerGame.undo();
    computerBoard.position(computerGame.fen(), false);
    renderMoveList();
    updateComputerStatus();
  });

  guidedBoard = Chessboard('chessBoard', {
    position: 'start',
    orientation: 'white',
    draggable: true,
    pieceTheme: 'https://chessboardjs.com/img/chesspieces/wikipedia/{piece}.png',
    onDragStart: guidedDragStart,
    onDrop: guidedDrop,
    onSnapEnd: () => guidedBoard.position(
      solutionMode && solutionFrames[solutionIndex] ? solutionFrames[solutionIndex].fen : guidedGame.fen(),
      false
    ),
  });

  computerBoard = Chessboard('computerBoard', {
    position: 'start',
    orientation: 'white',
    draggable: true,
    pieceTheme: 'https://chessboardjs.com/img/chesspieces/wikipedia/{piece}.png',
    onDragStart: computerDragStart,
    onDrop: computerDrop,
    onSnapEnd: () => computerBoard.position(computerGame.fen(), false),
  });

  if (window.enableClickMoves) {
    enableClickMoves({
      boardId: 'chessBoard',
      getGame: () => guidedGame,
      canSelect: (square, piece) => guidedDragStart(square, piece) !== false,
      tryMove: (from, to) => {
        const result = guidedDrop(from, to);
        guidedBoard.position(
          solutionMode && solutionFrames[solutionIndex] ? solutionFrames[solutionIndex].fen : guidedGame.fen(),
          false
        );
        return result !== 'snapback';
      },
    });
    enableClickMoves({
      boardId: 'computerBoard',
      getGame: () => computerGame,
      canSelect: (square, piece) => computerDragStart(square, piece) !== false,
      tryMove: (from, to) => {
        const result = computerDrop(from, to);
        computerBoard.position(computerGame.fen(), false);
        return result !== 'snapback';
      },
    });
  }

  window.addEventListener('resize', () => {
    guidedBoard.resize();
    computerBoard.resize();
    if (solutionMode && solutionFrames[solutionIndex]) {
      renderBoardVisuals(solutionFrames[solutionIndex].highlights, solutionFrames[solutionIndex].arrows);
    } else if (currentLesson && currentLesson.board_cues) {
      renderBoardVisuals(currentLesson.board_cues.highlights || {}, currentLesson.board_cues.arrows || []);
    }
  });

  fetch('/api/endgame/lessons')
    .then((response) => {
      if (!response.ok) throw new Error('Could not load lessons.');
      return response.json();
    })
    .then((data) => {
      lessons = data.lessons || [];
      renderLessonList();
      if (lessons.length) loadLesson(lessons[0].id);
      syncAccountCompletions();
    })
    .catch((error) => {
      $('lessonText').textContent = error.message;
    });

  startComputerGame();
})();