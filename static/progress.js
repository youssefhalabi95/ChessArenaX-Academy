/* Completion checkboxes. Requires <meta name="csrf-token">. */
(function () {
  var csrf = (document.querySelector('meta[name="csrf-token"]') || {}).content || "";
  var cache = null;

  function load() {
    if (cache) return Promise.resolve(cache);
    return fetch("/api/progress", { credentials: "same-origin" })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        cache = { loggedIn: data.logged_in, done: new Set(data.completed) };
        return cache;
      })
      .catch(function () { cache = { loggedIn: false, done: new Set() }; return cache; });
  }

  function save(key, done) {
    return fetch("/api/progress", {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf },
      body: JSON.stringify({ key: key, done: done })
    }).then(function (r) {
      if (!r.ok) throw new Error("save failed");
      return r.json();
    });
  }

  // Renders a tick box into `container` for `key`. `label` is the visible text.
  // Loads the signed-in user's completed keys (empty for guests).
  window.loadCompletions = function () {
    return load().then(function (state) {
      return { loggedIn: state.loggedIn, done: Array.from(state.done) };
    });
  };

  window.renderCompletionBox = function (container, key, label, options) {
    options = options || {};
    container.innerHTML = "";
    var wrap = document.createElement("label");
    wrap.className = "completion-box";
    var box = document.createElement("input");
    box.type = "checkbox";
    var text = document.createElement("span");
    text.textContent = " " + label;
    var note = document.createElement("div");
    note.className = "completion-note";
    wrap.appendChild(box);
    wrap.appendChild(text);
    container.appendChild(wrap);
    container.appendChild(note);

    load().then(function (state) {
      box.checked = state.done.has(key);
      if (!state.loggedIn) {
        box.disabled = true;
        note.innerHTML = 'Sign in to save your progress. <a href="/login">Sign in</a>';
      }
    });

    box.addEventListener("change", function () {
      var wanted = box.checked;
      if (options.guard) {
        var problem = options.guard(wanted);
        if (problem) {
          box.checked = !wanted;
          note.textContent = problem;
          return;
        }
      }
      box.disabled = true;
      save(key, wanted).then(function () {
        if (cache) {
          if (wanted) cache.done.add(key); else cache.done.delete(key);
        }
        note.textContent = wanted ? "Marked as completed." : "Marked as not completed.";
        if (options.onChange) options.onChange(wanted);
      }).catch(function () {
        box.checked = !wanted;
        note.textContent = "Could not save. Check your connection and try again.";
      }).finally(function () {
        box.disabled = false;
      });
    });
  };
})();
