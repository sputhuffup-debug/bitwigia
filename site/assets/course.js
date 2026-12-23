/* Interactive quizzes and flashcards for the course site.
 * Data comes from <script type="application/json"> blocks written by
 * scripts/build_quizzes.py. No dependencies. */
(function () {
  "use strict";

  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "text") node.textContent = attrs[k];
      else if (k === "class") node.className = attrs[k];
      else if (k.indexOf("on") === 0) node.addEventListener(k.slice(2), attrs[k]);
      else node.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) { if (c) node.appendChild(c); });
    return node;
  }

  function readData(container, selector) {
    var script = container.parentNode.querySelector(selector);
    return script ? JSON.parse(script.textContent) : null;
  }

  function shuffle(list) {
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  /* ---------------- Quiz ---------------- */

  function buildQuestion(q, index, onAnswered) {
    var box = el("div", { class: "quiz-q" });
    box.appendChild(el("div", { class: "quiz-meta", text: "Question " + (index + 1) + " · " + q.difficulty }));
    box.appendChild(el("h3", { text: q.question }));
    var body = el("div");
    box.appendChild(body);
    var getAnswer;
    var name = "q-" + q.id + "-" + Math.random().toString(36).slice(2);

    if (q.type === "multiple_choice" || q.type === "true_false") {
      var opts = q.type === "true_false" ? ["True", "False"] : q.options;
      opts.forEach(function (text, i) {
        var input = el("input", { type: "radio", name: name, value: String(i) });
        body.appendChild(el("label", { class: "quiz-opt" }, [input, document.createTextNode(text)]));
      });
      getAnswer = function () {
        var checked = body.querySelector("input:checked");
        if (!checked) return null;
        var i = Number(checked.value);
        return q.type === "true_false" ? i === 0 : i;
      };
    } else if (q.type === "ordering") {
      body.appendChild(el("p", { class: "quiz-meta", text: "Use the arrows to put these in order" }));
      var order = q.options.map(function (_, i) { return i; });
      var list = el("ol", { class: "quiz-order" });
      body.appendChild(list);
      var render = function () {
        list.innerHTML = "";
        order.forEach(function (optIndex, pos) {
          var up = el("button", { type: "button", text: "↑", "aria-label": "Move up", onclick: function () {
            if (pos > 0) { order.splice(pos - 1, 0, order.splice(pos, 1)[0]); render(); }
          } });
          var down = el("button", { type: "button", text: "↓", "aria-label": "Move down", onclick: function () {
            if (pos < order.length - 1) { order.splice(pos + 1, 0, order.splice(pos, 1)[0]); render(); }
          } });
          up.disabled = pos === 0;
          down.disabled = pos === order.length - 1;
          list.appendChild(el("li", {}, [el("span", { text: (pos + 1) + ". " + q.options[optIndex] }), up, down]));
        });
      };
      render();
      getAnswer = function () { return order.slice(); };
    }

    var feedback = el("div");
    var check = el("button", { type: "button", class: "primary", text: "Check answer" });
    check.addEventListener("click", function () {
      var given = getAnswer();
      if (given === null) {
        feedback.className = "quiz-feedback wrong";
        feedback.textContent = "Pick an answer first.";
        return;
      }
      var right = JSON.stringify(given) === JSON.stringify(q.answer);
      feedback.className = "quiz-feedback " + (right ? "right" : "wrong");
      feedback.innerHTML = "";
      var verdict = right ? "Correct. " : "Not quite. ";
      if (!right) {
        if (q.type === "multiple_choice") verdict += "The answer is: " + q.options[q.answer] + ". ";
        else if (q.type === "true_false") verdict += "The answer is: " + (q.answer ? "True" : "False") + ". ";
        else verdict += "The order is: " + q.answer.map(function (i) { return q.options[i]; }).join(" → ") + ". ";
      }
      feedback.appendChild(el("strong", { text: verdict }));
      feedback.appendChild(document.createTextNode(q.explanation));
      check.disabled = true;
      box.querySelectorAll("input, .quiz-order button").forEach(function (b) { b.disabled = true; });
      onAnswered(right);
    });
    box.appendChild(check);
    box.appendChild(feedback);
    return box;
  }

  function initQuiz(container) {
    if (container.dataset.ready) return;
    container.dataset.ready = "1";
    var questions = readData(container, ".quiz-data");
    if (!questions) return;

    function start() {
      container.innerHTML = "";
      var answered = 0, correct = 0;
      var score = el("div", { class: "quiz-score" });
      var retry = el("button", { type: "button", text: "Try again", onclick: start });
      retry.style.display = "none";
      questions.forEach(function (q, i) {
        container.appendChild(buildQuestion(q, i, function (right) {
          answered += 1;
          if (right) correct += 1;
          score.textContent = "Score: " + correct + " / " + questions.length +
            (answered === questions.length ? (correct === questions.length ? " · Perfect!" : " · Read the explanations, then try again.") : "");
          if (answered === questions.length) retry.style.display = "";
        }));
      });
      container.appendChild(score);
      container.appendChild(retry);
    }
    start();
  }

  /* ---------------- Flashcards ---------------- */

  function initFlashcards(container) {
    if (container.dataset.ready) return;
    container.dataset.ready = "1";
    var data = readData(container, ".flashcard-data");
    if (!data) return;

    var filter = el("select", { "aria-label": "Choose a deck" });
    filter.appendChild(el("option", { value: "all", text: "All cards" }));
    filter.appendChild(el("option", { value: "glossary", text: "Glossary terms" }));
    Object.keys(data.decks).forEach(function (id) {
      filter.appendChild(el("option", { value: id, text: "Quiz: " + data.decks[id] }));
    });

    var deck = [], flipped = false;
    var side = el("div", { class: "fc-side" });
    var main = el("div", { class: "fc-main" });
    var note = el("div", { class: "fc-note" });
    var card = el("div", { class: "fc-card", tabindex: "0", role: "button", "aria-live": "polite" }, [side, main, note]);
    var progress = el("div", { class: "fc-progress" });

    function pick() {
      var v = filter.value;
      deck = shuffle(data.cards.filter(function (c) {
        return v === "all" || (v === "glossary" ? c.deck === "glossary" : (c.deck === "quiz" && c.module === v));
      }));
      flipped = false;
      show();
    }
    function show() {
      if (!deck.length) {
        side.textContent = "";
        main.textContent = "Round complete. Pick a deck or press Restart.";
        note.textContent = "";
        progress.textContent = "0 cards left";
        return;
      }
      var c = deck[0];
      side.textContent = flipped ? "Answer" : (c.deck === "glossary" ? "Term" : "Question");
      main.textContent = flipped ? c.back : c.front;
      note.textContent = flipped && c.note ? c.note : (flipped ? "" : "Click or press Space to flip");
      progress.textContent = deck.length + " card" + (deck.length === 1 ? "" : "s") + " left";
    }
    function flip() { if (deck.length) { flipped = !flipped; show(); } }
    function gotIt() { deck.shift(); flipped = false; show(); }
    function again() { if (deck.length) { deck.push(deck.shift()); flipped = false; show(); } }

    card.addEventListener("click", flip);
    card.addEventListener("keydown", function (e) {
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); flip(); }
      else if (e.key === "ArrowRight") gotIt();
      else if (e.key === "ArrowLeft") again();
    });
    filter.addEventListener("change", pick);

    container.appendChild(el("div", { class: "fc-controls" }, [
      filter,
      el("button", { type: "button", text: "Restart", onclick: pick }),
      progress,
    ]));
    container.appendChild(card);
    container.appendChild(el("div", { class: "fc-controls" }, [
      el("button", { type: "button", text: "Again (←)", onclick: again }),
      el("button", { type: "button", class: "primary", text: "Got it (→)", onclick: gotIt }),
    ]));
    pick();
  }

  /* ---------------- Glossary term popups ---------------- */

  var pop = null, popFor = null;

  function closeTerm(returnFocus) {
    if (!pop) return;
    pop.remove();
    if (popFor) {
      popFor.setAttribute("aria-expanded", "false");
      if (returnFocus) popFor.focus();
    }
    pop = null; popFor = null;
  }

  function placeTerm() {
    if (!pop || !popFor) return;
    var r = popFor.getBoundingClientRect();
    var w = pop.offsetWidth, h = pop.offsetHeight, gap = 8;
    var left = Math.min(Math.max(8, r.left + r.width / 2 - w / 2), document.documentElement.clientWidth - w - 8);
    var below = r.bottom + gap + h <= window.innerHeight || r.top - gap - h < 0;
    pop.classList.toggle("above", !below);
    pop.style.left = (left + window.scrollX) + "px";
    pop.style.top = ((below ? r.bottom + gap : r.top - gap - h) + window.scrollY) + "px";
    pop.style.setProperty("--arrow-x", (r.left + r.width / 2 - left) + "px");
  }

  function openTerm(btn) {
    closeTerm(false);
    var id = "term-pop";
    pop = el("div", { class: "term-pop", id: id, role: "dialog", "aria-label": btn.dataset.term }, [
      el("div", { class: "term-pop-title", text: btn.dataset.term }),
      el("p", { text: btn.dataset.def }),
      el("a", { href: btn.dataset.href, text: "Open in the glossary" }),
    ]);
    document.body.appendChild(pop);
    popFor = btn;
    btn.setAttribute("aria-expanded", "true");
    btn.setAttribute("aria-controls", id);
    placeTerm();
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest("button.term");
    if (btn) {
      if (btn === popFor) closeTerm(false); else openTerm(btn);
      return;
    }
    if (pop && !pop.contains(e.target)) closeTerm(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && pop) closeTerm(true);
  });
  window.addEventListener("resize", placeTerm);

  /* ---------------- "Done when" checklists: remember the ticks ---------------- */

  function initChecklists() {
    var seen = {};
    document.querySelectorAll(".task-list-item input[type=checkbox]").forEach(function (box) {
      var label = box.closest("li").textContent.trim().replace(/\s+/g, " ");
      seen[label] = (seen[label] || 0) + 1;
      var key = "bitwigia:" + location.pathname + ":" + label + (seen[label] > 1 ? "#" + seen[label] : "");
      try {
        if (localStorage.getItem(key)) box.checked = true;
        box.addEventListener("change", function () {
          if (box.checked) localStorage.setItem(key, "1"); else localStorage.removeItem(key);
        });
      } catch (e) { /* storage blocked: the boxes still work, they just reset */ }
    });
  }

  function init() {
    initChecklists();
    closeTerm(false);
    document.querySelectorAll(".quiz").forEach(initQuiz);
    document.querySelectorAll(".flashcards").forEach(initFlashcards);
  }

  if (window.document$ && window.document$.subscribe) window.document$.subscribe(init);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
