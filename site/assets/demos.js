/* "Hear it" demos: small players inside the lessons. Everything is made live with the Web
 * Audio API, so there are no audio files. A lesson places one with a :demo-KEY: line;
 * site/demos.yml holds the titles and scripts/validate.py checks the keys. No dependencies.
 *
 * Note numbers follow Bitwig's names: C3 = 60, A1 = 45 (110 Hz), A3 = 69 (440 Hz). */
(function () {
  "use strict";

  var DEMOS = {};
  var ctx = null, master = null, meter = null;
  var current = null; // the demo that is playing: { bus, timers, stop }

  /* ---------------- Small helpers ---------------- */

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

  var NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"];
  function midi(name) {
    var m = /^([A-G]#?)(-?\d)$/.exec(name);
    return NAMES.indexOf(m[1]) + 12 * (Number(m[2]) + 2);
  }
  function hz(note) { return 440 * Math.pow(2, (note - 69) / 12); }
  function noteName(n) { return NAMES[n % 12] + (Math.floor(n / 12) - 2); }
  function db(v) { return Math.pow(10, v / 20); }

  /* ---------------- Audio engine ---------------- */

  function audio() {
    if (!ctx) {
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      master = ctx.createGain();
      master.gain.value = 0.5;
      var limit = ctx.createDynamicsCompressor(); // safety net: nothing here can get loud
      limit.threshold.value = -6; limit.ratio.value = 20; limit.attack.value = 0.002; limit.release.value = 0.1;
      meter = ctx.createAnalyser();
      meter.fftSize = 2048;
      master.connect(limit); limit.connect(meter); meter.connect(ctx.destination);
    }
    if (ctx.state === "suspended") ctx.resume();
    return ctx;
  }

  function stopAll() {
    if (!current) return;
    var old = current;
    current = null;
    old.timers.forEach(clearInterval);
    old.bus.gain.setTargetAtTime(0, ctx.currentTime, 0.015);
    setTimeout(function () { old.bus.disconnect(); }, 150);
    if (old.stop) old.stop();
  }

  /* Start a new sound. Only one demo plays at a time. */
  function begin(onStop) {
    audio();
    stopAll();
    var bus = ctx.createGain();
    bus.connect(master);
    current = { bus: bus, timers: [], stop: onStop };
    return current;
  }

  /* Run fn at an audio time, for lighting up keys and steps. */
  function visual(session, time, fn) {
    setTimeout(function () { if (current === session) fn(); }, Math.max(0, (time - ctx.currentTime) * 1000));
  }

  /* Call onStep(step, time, stepSeconds) for ever, a little ahead of the clock. */
  function loop(session, getBpm, steps, onStep, getSwing) {
    var step = 0, next = ctx.currentTime + 0.08;
    function tick() {
      if (next < ctx.currentTime - 0.3) next = ctx.currentTime + 0.05; // the tab was asleep
      while (next < ctx.currentTime + 0.12) {
        var len = 60 / getBpm() / 4;
        var late = getSwing && step % 2 ? len * getSwing() : 0;
        onStep(step, next + late, len);
        next += len;
        step = (step + 1) % steps;
      }
    }
    tick();
    session.timers.push(setInterval(tick, 25));
  }

  /* ---------------- Sounds ---------------- */

  var noiseBuffer = null;
  function noise() {
    if (!noiseBuffer) {
      noiseBuffer = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
      var d = noiseBuffer.getChannelData(0);
      for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    }
    var src = ctx.createBufferSource();
    src.buffer = noiseBuffer; src.loop = true;
    return src;
  }

  function burst(out, t, type, freq, level, decay) {
    var n = noise(), f = ctx.createBiquadFilter(), g = ctx.createGain();
    f.type = type; f.frequency.value = freq;
    g.gain.setValueAtTime(level, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + decay);
    n.connect(f); f.connect(g); g.connect(out);
    n.start(t); n.stop(t + decay + 0.02);
  }

  function thump(out, t, from, to, level, decay) {
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.frequency.setValueAtTime(from, t);
    o.frequency.exponentialRampToValueAtTime(to, t + 0.07);
    g.gain.setValueAtTime(level, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + decay);
    o.connect(g); g.connect(out);
    o.start(t); o.stop(t + decay + 0.02);
  }

  var DRUM = {
    kick: function (out, t, v) { thump(out, t, 170, 48, 1.0 * v, 0.32); },
    snare: function (out, t, v) { thump(out, t, 240, 170, 0.35 * v, 0.12); burst(out, t, "highpass", 1500, 0.45 * v, 0.17); },
    clap: function (out, t, v) {
      [0, 0.012, 0.024].forEach(function (d) { burst(out, t + d, "bandpass", 1500, 0.8 * v, d === 0.024 ? 0.18 : 0.02); });
    },
    hat: function (out, t, v) { burst(out, t, "highpass", 8000, 0.28 * v, 0.045); },
    open: function (out, t, v) { burst(out, t, "highpass", 7000, 0.25 * v, 0.24); },
    click: function (out, t, v) { thump(out, t, v > 0.8 ? 1700 : 1150, v > 0.8 ? 1650 : 1100, 0.5 * v, 0.05); }
  };

  /* Play one note. o: type, cutoff, level, attack, decay, sustain, release, detune */
  function tone(out, note, t, dur, o) {
    o = o || {};
    var g = ctx.createGain(), f = ctx.createBiquadFilter();
    var level = o.level || 0.2, a = o.attack || 0.006, d = o.decay || 0.3, r = o.release || 0.08;
    var sus = Math.max(0.0008, level * (o.sustain === undefined ? 0.6 : o.sustain));
    f.type = "lowpass"; f.frequency.value = o.cutoff || 3000;
    var end = t + Math.max(dur, a + 0.01);
    g.gain.setValueAtTime(0.0008, t);
    g.gain.linearRampToValueAtTime(level, t + a);
    g.gain.setTargetAtTime(sus, t + a, d / 3);
    g.gain.setTargetAtTime(0.0001, end, r / 3);
    f.connect(g); g.connect(out);
    (o.detune ? [-o.detune, o.detune] : [0]).forEach(function (cents) {
      var osc = ctx.createOscillator();
      osc.type = o.type || "triangle"; osc.frequency.value = hz(note); osc.detune.value = cents;
      osc.connect(f); osc.start(t); osc.stop(end + r * 2 + 0.05);
    });
  }

  var KEYS = { type: "triangle", cutoff: 2600, level: 0.24, decay: 0.9, sustain: 0.45, release: 0.25 };
  var BASS = { type: "sawtooth", cutoff: 420, level: 0.42, decay: 0.2, sustain: 0.7, release: 0.06 };
  var PLUCK = { type: "square", cutoff: 2400, level: 0.13, decay: 0.3, sustain: 0.15, release: 0.15 };
  var SOFT = { type: "sawtooth", cutoff: 1100, level: 0.07, attack: 0.03, decay: 0.8, sustain: 0.8, release: 0.3, detune: 7 };

  /* ---------------- Page controls ---------------- */

  function row(children) { return el("div", { class: "demo-row" }, children); }

  function playButton(start, label) {
    label = label || "Play";
    var b = el("button", { type: "button", class: "primary demo-play", text: "▶ " + label });
    b.addEventListener("click", function () {
      if (b.dataset.on) { stopAll(); return; }
      start(function () { delete b.dataset.on; b.textContent = "▶ " + label; });
      b.dataset.on = "1"; b.textContent = "■ Stop";
    });
    return b;
  }

  function slider(label, min, max, value, step, show, onChange) {
    var out = el("output", { text: show(value) });
    var input = el("input", { type: "range", min: min, max: max, step: step, value: value, "aria-label": label });
    input.addEventListener("input", function () { out.textContent = show(Number(input.value)); onChange(Number(input.value)); });
    var node = el("label", { class: "demo-slider" }, [el("span", { text: label }), input, out]);
    node.set = function (v) { input.value = v; out.textContent = show(v); onChange(v); };
    return node;
  }

  /* A row of buttons where one is chosen. items: [[label, value], ...] */
  function pick(items, onPick, first) {
    var buttons = items.map(function (item) {
      var b = el("button", { type: "button", text: item[0], "aria-pressed": "false" });
      b.addEventListener("click", function () { mark(b); onPick(item[1], item[0]); });
      return b;
    });
    function mark(b) { buttons.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); }
    if (first !== undefined) mark(buttons[first]);
    var node = row(buttons);
    node.clear = function () { mark(null); };
    return node;
  }

  function toggle(label, on, onChange) {
    var b = el("button", { type: "button", text: label, "aria-pressed": String(on) });
    b.addEventListener("click", function () {
      on = !on;
      b.setAttribute("aria-pressed", String(on));
      onChange(on);
    });
    return b;
  }

  /* Buttons that each play one short example. items: [[label, fn(session, t) -> seconds]] */
  function examples(root, items) {
    var buttons = [];
    items.forEach(function (item) {
      var b = el("button", { type: "button", text: "▶ " + item[0] });
      b.addEventListener("click", function () {
        var s = begin(function () { b.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true");
        var secs = item[1](s, ctx.currentTime + 0.06);
        setTimeout(function () { if (current === s) stopAll(); }, (secs + 0.5) * 1000);
      });
      buttons.push(b);
    });
    root.appendChild(row(buttons));
  }

  /* Live picture of the wave that is playing. */
  function scope(root) {
    var c = el("canvas", { class: "demo-scope", width: "600", height: "110", role: "img", "aria-label": "Live picture of the sound wave" });
    root.appendChild(c);
    var g = c.getContext("2d");
    return function (session) {
      var data = new Float32Array(meter.fftSize);
      (function draw() {
        g.clearRect(0, 0, c.width, c.height);
        if (current !== session) return;
        meter.getFloatTimeDomainData(data);
        var start = 0;
        while (start < 1000 && !(data[start] <= 0 && data[start + 1] > 0)) start++;
        g.strokeStyle = "#ff8a1f"; g.lineWidth = 2.5; g.beginPath();
        for (var x = 0; x < 600; x++) {
          var y = 55 - Math.max(-1, Math.min(1, data[start + x] * 2.2)) * 50;
          if (x) g.lineTo(x, y); else g.moveTo(x, y);
        }
        g.stroke();
        requestAnimationFrame(draw);
      })();
    };
  }

  /* On-screen piano from C2 to C5. */
  function piano(root, onPress) {
    var keys = {}, box = el("div", { class: "demo-piano" });
    var whites = 0, from = midi("C2"), to = midi("C5"), total = 22;
    for (var n = from; n <= to; n++) {
      var black = NAMES[n % 12].length > 1;
      var k = el("button", { type: "button", class: black ? "black" : "white", "aria-label": noteName(n) });
      if (black) { k.style.left = (whites / total * 100) + "%"; }
      else { k.style.left = (whites / total * 100) + "%"; k.style.width = (100 / total) + "%"; whites++; k.appendChild(el("span", { text: n % 12 ? NAMES[n % 12] : noteName(n) })); }
      (function (note) {
        k.addEventListener("click", function () {
          if (onPress) { onPress(note); return; }
          var s = begin();
          tone(s.bus, note, ctx.currentTime + 0.02, 0.6, KEYS);
          flash(s, [note], ctx.currentTime, 0.6);
        });
      })(n);
      keys[n] = k;
      box.appendChild(k);
    }
    root.appendChild(el("div", { class: "demo-piano-wrap" }, [box]));
    function clear() { Object.keys(keys).forEach(function (n) { keys[n].classList.remove("lit"); }); }
    function flash(s, notes, t, dur) {
      visual(s, t, function () { notes.forEach(function (n) { if (keys[n]) keys[n].classList.add("lit"); }); });
      visual(s, t + dur * 0.95, function () { notes.forEach(function (n) { if (keys[n]) keys[n].classList.remove("lit"); }); });
    }
    return {
      flash: flash, clear: clear,
      mark: function (classes) {
        Object.keys(keys).forEach(function (n) { keys[n].classList.toggle("in-scale", classes.indexOf(n % 12) >= 0); });
      }
    };
  }

  /* Play notes on the piano picture and out loud. seq: [[notes, beats], ...] */
  function sequence(p, seq, beat, sound) {
    return function (s, t) {
      p.clear();
      var at = 0;
      seq.forEach(function (e) {
        var notes = e[0].map(midi), len = e[1] * beat, hold = len * (e[2] || 0.95);
        notes.forEach(function (n) { tone(s.bus, n, t + at, hold, sound || KEYS); });
        if (p.flash) p.flash(s, notes, t + at, hold);
        at += len;
      });
      return at;
    };
  }
  var NO_PIANO = { clear: function () {}, flash: null };

  /* ---------------- The course song: 120 BPM, Am F C G ---------------- */

  var CHORDS = [["A2", "C3", "E3"], ["F2", "A2", "C3"], ["C3", "E3", "G3"], ["G2", "B2", "D3"]];
  var ROOTS = ["A1", "F1", "C2", "G1"];
  // The course track melody: [bar, beat, note, beats]
  var TUNE = [
    [0, 0, "E4", 1], [0, 1, "D4", 1], [0, 2, "C4", 2], [1, 0, "A3", 1], [1, 1, "C4", 1], [1, 2, "D4", 2],
    [2, 0, "E4", 1], [2, 1, "D4", 1], [2, 2, "C4", 2], [3, 0, "A3", 1], [3, 1, "C4", 1], [3, 2, "B3", 2]
  ];
  var PARTS = ["Drums", "Bass", "Chords", "Melody"];

  /* The learner's own sounds from module 05 on. */
  var OWN = {
    Bass: { type: "sawtooth", cutoff: 330, level: 0.5, decay: 0.18, sustain: 0.4, release: 0.04 },
    Melody: { type: "sawtooth", cutoff: 3000, level: 0.2, decay: 0.45, sustain: 0.03, release: 0.12 },
    Chords: { type: "triangle", cutoff: 1500, level: 0.15, decay: 0.9, sustain: 0.5, release: 0.2 },
    Pad: { type: "sawtooth", cutoff: 850, level: 0.06, attack: 0.35, decay: 0.8, sustain: 0.9, release: 0.5, detune: 9 }
  };

  /* Schedule one sixteenth step of the song into out[part]. snd swaps the sound of a part. */
  function songStep(out, step, t, len, snd) {
    snd = snd || {};
    var bar = Math.floor(step / 16) % 4, s = step % 16;
    if (out.Drums) {
      if (s % 4 === 0) DRUM.kick(out.Drums, t, 0.9);
      if (s === 4 || s === 12) DRUM.clap(out.Drums, t, 0.7);
      if (s % 4 === 2) DRUM.hat(out.Drums, t, 0.8);
    }
    if (out.Bass && s % 4 === 2) tone(out.Bass, midi(ROOTS[bar]), t, len * 1.8, snd.Bass || BASS);
    if (out.Chords && s === 0) CHORDS[bar].forEach(function (n) { tone(out.Chords, midi(n), t, len * 15, snd.Chords || SOFT); });
    if (out.Pad && s === 0) CHORDS[bar].forEach(function (n) { tone(out.Pad, midi(n) + 12, t, len * 15.5, snd.Pad || OWN.Pad); });
    if (out.Melody && s % 4 === 0) {
      TUNE.forEach(function (n) {
        if (n[0] === bar && n[1] * 4 === s) tone(out.Melody, midi(n[2]), t, len * 4 * n[3] * 0.9, snd.Melody || PLUCK);
      });
    }
  }

  DEMOS["song-parts"] = function (root) {
    var on = {}, gains = {};
    PARTS.forEach(function (p) { on[p] = true; });
    root.appendChild(playButton(function (done) {
      var s = begin(done);
      PARTS.forEach(function (p) {
        gains[p] = ctx.createGain(); gains[p].gain.value = on[p] ? 1 : 0; gains[p].connect(s.bus);
      });
      loop(s, function () { return 120; }, 64, function (step, t, len) { songStep(gains, step, t, len); });
    }));
    root.appendChild(row(PARTS.map(function (p) {
      return toggle(p, true, function (v) {
        on[p] = v;
        if (gains[p]) gains[p].gain.setTargetAtTime(v ? 1 : 0, ctx.currentTime, 0.02);
      });
    })));
  };

  /* ---------------- The course track, module by module ---------------- */

  DEMOS["track-sounds"] = function (root) {
    var mode = 0;
    root.appendChild(playButton(function (done) {
      var s = begin(done);
      loop(s, function () { return 120; }, 64, function (step, t, len) {
        var out = { Drums: s.bus, Bass: s.bus, Chords: s.bus, Melody: s.bus };
        if (mode === 2) out.Pad = s.bus;
        songStep(out, step, t, len, mode ? OWN : null);
      });
    }));
    root.appendChild(pick([["Module 04 sounds", 0], ["Your own sounds", 1], ["Your own sounds + pad", 2]], function (m) { mode = m; }, 0));
  };

  /* The arrangement from module 06: [name, first bar, parts], then the last chord at bar 65. */
  var SONG = [
    ["Intro", 1, ["Pad"]], ["Verse", 9, ["Drums", "Bass", "Chords"]], ["Build", 25, ["Drums", "Chords", "Pad"]],
    ["Drop", 33, ["Drums", "Bass", "Chords", "Melody", "Pad"]], ["Breakdown", 49, ["Melody", "Pad"]],
    ["Outro", 57, ["Drums", "Bass"]]
  ];
  function sectionAt(bar) {
    var i = SONG.length - 1;
    while (SONG[i][1] > bar) i--;
    return i;
  }
  /* Schedule one sixteenth of the full song. pos counts from the start; out has one output per part. */
  function arrangement(out, pos, t, len) {
    var bar = Math.floor(pos / 16) + 1, q = pos % 16;
    if (bar > 64) {
      if (bar === 65 && q === 0) CHORDS[0].forEach(function (n) { tone(out.Pad, midi(n) + 12, t, len * 14, OWN.Pad); });
      return;
    }
    var sec = SONG[sectionAt(bar)], live = {}, open = bar < 25 ? 0 : bar < 33 ? (pos - 384) / 128 : 1;
    sec[2].forEach(function (p) { if (!(p === "Drums" && bar === 32)) live[p] = out[p]; });
    songStep(live, pos, t, len, Object.assign({}, OWN, { Chords: Object.assign({}, OWN.Chords, { cutoff: 700 * Math.pow(4, open) }) }));
    if (bar === 32) {
      if (q === 0 || q === 4) DRUM.kick(out.Drums, t, 0.9);
      if ([4, 8, 10, 12, 13, 14, 15].indexOf(q) >= 0) DRUM.clap(out.Drums, t, 0.45 + q / 40);
    }
    if (sec[0] === "Drop" && q % 4 === 3) DRUM.hat(out.Drums, t, 0.35);
  }

  DEMOS["track-song"] = function (root) {
    var pos = 0, lit = -1, playing = false, buttons;
    function light(i) {
      lit = i;
      Array.prototype.forEach.call(buttons.children, function (b, j) { b.setAttribute("aria-pressed", String(j === i)); });
    }
    var play = playButton(function (done) {
      var s = begin(function () { playing = false; if (pos >= 1040) pos = 0; done(); }), out = {};
      playing = true;
      PARTS.concat("Pad").forEach(function (p) { out[p] = s.bus; });
      loop(s, function () { return 120; }, 16, function (step, t, len) {
        if (pos >= 1040) return; // 65 bars: the song is over
        var i = sectionAt(Math.floor(pos / 16) + 1);
        if (pos % 16 === 0 && i !== lit) visual(s, t, function () { light(i); });
        arrangement(out, pos, t, len);
        pos++;
        if (pos === 1040) visual(s, t + 0.6, stopAll);
      });
    }, "Play the song");
    root.appendChild(row([play]));
    buttons = pick(SONG.map(function (x) { return [x[0] + " (bar " + x[1] + ")", x[1]]; }), function (bar) {
      pos = (bar - 1) * 16; lit = sectionAt(bar);
      if (!playing) play.click();
    }, 0);
    root.appendChild(buttons);
  };

  DEMOS["mix-desk"] = function (root) {
    var start = { Drums: [-14, 0], Bass: [2, 0], Chords: [6, 0], Melody: [-16, 0] };
    var nodes = {}, vals = {}, faders = {};
    root.appendChild(playButton(function (done) {
      var s = begin(done), out = {};
      PARTS.forEach(function (p) {
        var g = ctx.createGain(), pan = ctx.createStereoPanner();
        g.gain.value = db(vals[p][0]); pan.pan.value = vals[p][1];
        g.connect(pan); pan.connect(s.bus);
        nodes[p] = { g: g, pan: pan }; out[p] = g;
      });
      loop(s, function () { return 120; }, 64, function (step, t, len) { songStep(out, step, t, len); });
    }));
    PARTS.forEach(function (p) {
      vals[p] = start[p].slice();
      var vol = slider(p + " volume", -30, 6, vals[p][0], 1, function (v) { return (v > 0 ? "+" : "") + v + " dB"; }, function (v) {
        vals[p][0] = v; if (nodes[p]) nodes[p].g.gain.setTargetAtTime(db(v), ctx.currentTime, 0.02);
      });
      var pan = slider(p + " pan", -1, 1, 0, 0.1, function (v) {
        return Math.abs(v) < 0.05 ? "centre" : Math.round(Math.abs(v) * 100) + "% " + (v < 0 ? "left" : "right");
      }, function (v) { vals[p][1] = v; if (nodes[p]) nodes[p].pan.pan.setTargetAtTime(v, ctx.currentTime, 0.02); });
      faders[p] = vol;
      root.appendChild(el("div", { class: "demo-pair" }, [vol, pan]));
    });
    root.appendChild(row([el("button", { type: "button", text: "Show me one good balance", onclick: function () {
      faders.Drums.set(0); faders.Bass.set(-3); faders.Chords.set(-5); faders.Melody.set(-2);
    } })]));
  };

  var SECTIONS = [
    ["Intro", "Low", ["Chords"]], ["Build", "Medium", ["Chords", "Bass", "Roll"]],
    ["Drop", "High", ["Drums", "Bass", "Chords", "Melody"]], ["Breakdown", "Low", ["Chords", "Melody"]],
    ["Second drop", "High", ["Drums", "Bass", "Chords", "Melody"]], ["Outro", "Low", ["Drums", "Bass"]]
  ];
  DEMOS["song-sections"] = function (root) {
    var cells = SECTIONS.map(function (s) {
      return el("div", { class: "demo-section " + s[1].toLowerCase() }, [el("strong", { text: s[0] }), el("span", { text: s[1] + " energy" })]);
    });
    root.appendChild(playButton(function (done) {
      var s = begin(function () { cells.forEach(function (c) { c.classList.remove("lit"); }); done(); });
      loop(s, function () { return 124; }, 32 * SECTIONS.length, function (step, t, len) {
        var i = Math.floor(step / 32), sec = SECTIONS[i], inSec = step % 32, out = {};
        if (inSec === 0) {
          visual(s, t, function () { cells.forEach(function (c, j) { c.classList.toggle("lit", j === i); }); });
          if (sec[1] === "High") DRUM.open(s.bus, t, 2);
        }
        sec[2].forEach(function (p) { if (p !== "Roll") out[p] = s.bus; });
        songStep(out, step, t, len);
        // The build: a snare roll that gets busier, then half a beat of silence before the drop.
        if (sec[2].indexOf("Roll") >= 0 && inSec < 30 && inSec % (inSec < 16 ? 4 : inSec < 24 ? 2 : 1) === 0) {
          DRUM.snare(s.bus, t, 0.25 + inSec / 45);
        }
      });
    }, "Play the tiny song"));
    root.appendChild(el("div", { class: "demo-sections" }, cells));
  };

  /* ---------------- Rhythm ---------------- */

  var COUNTS = {
    pulse: { every: 4, words: ["•", "•", "•", "•"] },
    bar: { every: 4, words: ["1", "2", "3", "4"] },
    eighth: { every: 2, words: ["1", "&", "2", "&", "3", "&", "4", "&"] },
    sixteenth: { every: 1, words: ["1", "e", "&", "a", "2", "e", "&", "a", "3", "e", "&", "a", "4", "e", "&", "a"] }
  };
  DEMOS["count"] = function (root) {
    var mode = "pulse", bpm = 80, lights = el("div", { class: "demo-count" });
    function draw() {
      lights.innerHTML = "";
      COUNTS[mode].words.forEach(function (w) { lights.appendChild(el("span", { text: w })); });
    }
    draw();
    root.appendChild(playButton(function (done) {
      var s = begin(function () { draw(); done(); });
      loop(s, function () { return bpm; }, 16, function (step, t) {
        var c = COUNTS[mode];
        if (step % c.every) return;
        var strong = mode === "pulse" ? 0.7 : step === 0 ? 1 : step % 4 === 0 ? 0.7 : 0.3;
        DRUM.click(s.bus, t, strong);
        visual(s, t, function () {
          Array.prototype.forEach.call(lights.children, function (x, i) { x.classList.toggle("lit", i === step / c.every); });
        });
      });
    }));
    root.appendChild(pick([["Just the pulse", "pulse"], ["Four beats in a bar", "bar"], ["Eighth notes", "eighth"], ["Sixteenth notes", "sixteenth"]],
      function (v) { mode = v; draw(); }, 0));
    root.appendChild(lights);
    root.appendChild(slider("Tempo", 50, 140, bpm, 1, function (v) { return v + " BPM"; }, function (v) { bpm = v; }));
  };

  /* Step sequencer. patterns: name -> { bpm, swing, rows: {drum: "x..."} }; x hit, s soft hit */
  function stepGrid(root, patterns, first) {
    var ROWS = [["Hi-hat", "hat"], ["Open hat", "open"], ["Snare", "snare"], ["Kick", "kick"]];
    var cells = {}, state = {}, bpm = 120, swing = 0;
    var grid = el("div", { class: "demo-grid" });
    grid.appendChild(el("span"));
    for (var i = 0; i < 16; i++) grid.appendChild(el("span", { class: "num", text: i % 4 ? "" : String(i / 4 + 1) }));
    ROWS.forEach(function (r) {
      grid.appendChild(el("span", { class: "name", text: r[0] }));
      cells[r[1]] = []; state[r[1]] = [];
      for (var c = 0; c < 16; c++) {
        (function (c) {
          var b = el("button", { type: "button", class: c % 4 ? "" : "beat", "aria-label": r[0] + ", step " + (c + 1), "aria-pressed": "false" });
          b.addEventListener("click", function () { state[r[1]][c] = state[r[1]][c] ? 0 : 1; paint(r[1], c); });
          cells[r[1]].push(b); state[r[1]].push(0); grid.appendChild(b);
        })(c);
      }
    });
    function paint(d, c) {
      var v = state[d][c];
      cells[d][c].setAttribute("aria-pressed", String(!!v));
      cells[d][c].classList.toggle("soft", v > 0 && v < 1);
    }
    var tempo = slider("Tempo", 60, 180, bpm, 1, function (v) { return v + " BPM"; }, function (v) { bpm = v; });
    function load(p) {
      ROWS.forEach(function (r) {
        for (var c = 0; c < 16; c++) {
          var ch = (p.rows[r[1]] || "")[c];
          state[r[1]][c] = ch === "x" ? 1 : ch === "s" ? 0.35 : 0;
          paint(r[1], c);
        }
      });
      swing = p.swing || 0;
      tempo.set(p.bpm);
    }
    root.appendChild(playButton(function (done) {
      var s = begin(function () { root.querySelectorAll(".now").forEach(function (x) { x.classList.remove("now"); }); done(); });
      loop(s, function () { return bpm; }, 16, function (step, t) {
        ROWS.forEach(function (r) { var v = state[r[1]][step]; if (v) DRUM[r[1]](s.bus, t, v); });
        visual(s, t, function () {
          ROWS.forEach(function (r) { cells[r[1]].forEach(function (b, i) { b.classList.toggle("now", i === step); }); });
        });
      }, function () { return swing; });
    }));
    root.appendChild(pick(Object.keys(patterns).map(function (k) { return [k, patterns[k]]; }), load, first));
    root.appendChild(el("div", { class: "demo-grid-wrap" }, [grid]));
    root.appendChild(tempo);
    load(patterns[Object.keys(patterns)[first]]);
  }

  var K4 = "x...x...x...x...", BACK = "....x.......x...", H8 = "x.x.x.x.x.x.x.x.";
  DEMOS["beat-layers"] = function (root) {
    stepGrid(root, {
      "1. Kick on 1 and 3": { bpm: 100, rows: { kick: "x.......x......." } },
      "2. Add snare on 2 and 4": { bpm: 100, rows: { kick: "x.......x.......", snare: BACK } },
      "3. Add hi-hats": { bpm: 100, rows: { kick: "x.......x.......", snare: BACK, hat: H8 } },
      "4. Move one kick": { bpm: 100, rows: { kick: "x.........x.....", snare: BACK, hat: H8 } }
    }, 0);
  };
  DEMOS["beat-genres"] = function (root) {
    stepGrid(root, {
      "House": { bpm: 124, rows: { kick: K4, snare: BACK, open: "..x...x...x...x." } },
      "Rock": { bpm: 110, rows: { kick: "x.......x.x.....", snare: BACK, hat: H8 } },
      "Boom bap": { bpm: 90, swing: 0.3, rows: { kick: "x......x..x.....", snare: BACK, hat: H8 } },
      "Trap": { bpm: 140, rows: { kick: "x.........x.....", snare: "........x.......", hat: "xxxxxxxxxxxxxxxx" } },
      "Drum and bass": { bpm: 172, rows: { kick: "x.........x.....", snare: BACK, hat: H8 } },
      "Synthwave": { bpm: 100, rows: { kick: "x.......x.......", snare: BACK, hat: "xxxxxxxxxxxxxxxx" } },
      "Reggaeton": { bpm: 95, rows: { kick: K4, snare: "...x..x....x..x." } }
    }, 0);
  };
  DEMOS["velocity"] = function (root) {
    stepGrid(root, {
      "Every hit the same": { bpm: 112, rows: { kick: K4, snare: BACK, hat: H8 } },
      "Softer in-between hats": { bpm: 112, rows: { kick: K4, snare: BACK, hat: "x.s.x.s.x.s.x.s." } }
    }, 0);
  };

  /* ---------------- Sound ---------------- */

  DEMOS["tone"] = function (root) {
    var type = "sine", freq = 220, vol = -12, osc = null, g = null;
    function show(f) { return f >= 1000 ? (f / 1000).toFixed(1) + " kHz" : Math.round(f) + " Hz"; }
    var picture;
    root.appendChild(playButton(function (done) {
      var s = begin(function () { osc = null; done(); });
      osc = ctx.createOscillator(); g = ctx.createGain();
      osc.type = type; osc.frequency.value = freq; g.gain.value = db(vol);
      osc.connect(g); g.connect(s.bus); osc.start();
      picture(s);
    }));
    root.appendChild(pick([["Sine", "sine"], ["Triangle", "triangle"], ["Square", "square"], ["Saw", "sawtooth"]],
      function (v) { type = v; if (osc) osc.type = v; }, 0));
    var pitch = slider("Frequency", 0, 100, 0, 0.5, function (v) { return show(50 * Math.pow(160, v / 100)); }, function (v) {
      freq = 50 * Math.pow(160, v / 100); if (osc) osc.frequency.setTargetAtTime(freq, ctx.currentTime, 0.02);
    });
    pitch.set(100 * Math.log(220 / 50) / Math.log(160));
    root.appendChild(pitch);
    root.appendChild(slider("Volume", -40, -6, vol, 1, function (v) { return v + " dB"; }, function (v) {
      vol = v; if (osc) g.gain.setTargetAtTime(db(v), ctx.currentTime, 0.02);
    }));
    picture = scope(root);
  };

  DEMOS["loudness"] = function (root) {
    function pair(change) {
      return function (s, t) {
        tone(s.bus, 69, t, 0.8, { type: "triangle", level: 0.35, sustain: 1, release: 0.05 });
        tone(s.bus, 69, t + 1, 0.8, { type: "triangle", level: 0.35 * db(change), sustain: 1, release: 0.05 });
        return 2;
      };
    }
    examples(root, [["1 dB quieter", pair(-1)], ["3 dB quieter", pair(-3)], ["6 dB quieter", pair(-6)], ["10 dB quieter", pair(-10)]]);
  };

  function shaper(amount, hard) {
    var w = ctx.createWaveShaper(), curve = new Float32Array(2049);
    for (var i = 0; i < 2049; i++) {
      var x = i / 1024 - 1;
      curve[i] = hard ? Math.max(-1, Math.min(1, x * amount)) : Math.tanh(x * amount);
    }
    w.curve = curve; w.oversample = "2x";
    return w;
  }

  DEMOS["clipping"] = function (root) {
    function play(clip) {
      return function (s, t) {
        var g = ctx.createGain(), out = s.bus;
        if (clip) { var w = shaper(9, true), down = ctx.createGain(); down.gain.value = 0.3; w.connect(down); down.connect(s.bus); out = w; }
        g.connect(out);
        ["A2", "C3", "E3"].forEach(function (n) { tone(g, midi(n), t, 2, { type: "sine", level: 0.22, sustain: 1 }); });
        return 2.2;
      };
    }
    examples(root, [["Clean", play(false)], ["Clipped", play(true)]]);
  };

  DEMOS["panning"] = function (root) {
    var where = 0, pan = null;
    root.appendChild(playButton(function (done) {
      var s = begin(function () { pan = null; done(); });
      pan = ctx.createStereoPanner(); pan.pan.value = where; pan.connect(s.bus);
      loop(s, function () { return 100; }, 16, function (step, t, len) {
        if (step % 2 === 0) DRUM.hat(pan, t, 1.6);
        if (step % 4 === 0) tone(pan, midi("A3"), t, len, PLUCK);
      });
    }));
    root.appendChild(slider("Pan", -1, 1, 0, 0.05, function (v) {
      return Math.abs(v) < 0.03 ? "centre" : Math.round(Math.abs(v) * 100) + "% " + (v < 0 ? "left" : "right");
    }, function (v) { where = v; if (pan) pan.pan.setTargetAtTime(v, ctx.currentTime, 0.02); }));
  };

  DEMOS["midi-audio"] = function (root) {
    // The same four notes. MIDI can change instrument; a recording can only be played back.
    var NOTES = ["A3", "C4", "E4", "D4"];
    function notes(sound, up) {
      return function (s, t) {
        NOTES.forEach(function (n, i) { tone(s.bus, midi(n) + (up || 0), t + i * 0.4, 0.36, sound); });
        return 1.8;
      };
    }
    examples(root, [["Notes on a soft keys sound", notes(KEYS)], ["Same notes on a plucky synth", notes(PLUCK)],
      ["Same notes, moved up", notes(KEYS, 5)]]);
  };

  /* ---------------- Notes, chords, melody ---------------- */

  var SCALES = {
    major: ["C3", "D3", "E3", "F3", "G3", "A3", "B3", "C4"],
    minor: ["A2", "B2", "C3", "D3", "E3", "F3", "G3", "A3"],
    penta: ["A2", "C3", "D3", "E3", "G3", "A3"],
    all: []
  };
  DEMOS["keyboard"] = function (root) {
    var scale = "all", p;
    var play = el("div");
    root.appendChild(pick([["Every key", "all"], ["C major", "major"], ["A minor", "minor"], ["A minor pentatonic", "penta"]], function (v) {
      scale = v;
      p.mark(SCALES[v].map(function (n) { return midi(n) % 12; }));
    }, 0));
    p = piano(root);
    root.appendChild(play);
    examples(play, [["Play it going up", function (s, t) {
      var notes = SCALES[scale];
      if (!notes.length) { notes = []; for (var n = midi("C3"); n <= midi("C4"); n++) notes.push(noteName(n)); }
      return sequence(p, notes.map(function (n, i) { return [[n], i === notes.length - 1 ? 2 : 1]; }), 0.32)(s, t);
    }]]);
  };

  DEMOS["octaves"] = function (root) {
    var p = piano(root);
    examples(root, [["A2, A3, A4: same note, higher", sequence(p, [[["A2"], 1], [["A3"], 1], [["A4"], 2]], 0.6)],
      ["A3, then E4: a different note", sequence(p, [[["A3"], 1], [["E4"], 2]], 0.6)]]);
  };

  DEMOS["home-note"] = function (root) {
    var tune = ["E3", "G3", "C4", "B3", "A3", "G3", "E3", "D3"];
    function over(bass, last) {
      return function (s, t) {
        tone(s.bus, midi(bass), t, 3.6, { type: "sawtooth", cutoff: 500, level: 0.25, sustain: 1, release: 0.4 });
        tune.concat([last]).forEach(function (n, i) { tone(s.bus, midi(n), t + 0.3 + i * 0.32, i === 8 ? 0.9 : 0.3, KEYS); });
        return 4;
      };
    }
    examples(root, [["Tune over a low C", over("C2", "C3")], ["Same tune over a low A", over("A1", "A2")]]);
  };

  DEMOS["chord-steps"] = function (root) {
    var p = piano(root);
    examples(root, [
      ["1. C", sequence(p, [[["C3"], 2]], 0.5)], ["2. E", sequence(p, [[["E3"], 2]], 0.5)], ["3. G", sequence(p, [[["G3"], 2]], 0.5)],
      ["4. All three: C major", sequence(p, [[["C3", "E3", "G3"], 4]], 0.5)],
      ["5. E moves down one key: C minor", sequence(p, [[["C3", "D#3", "G3"], 4]], 0.5)],
      ["Major, then minor", sequence(p, [[["C3", "E3", "G3"], 3], [["C3", "D#3", "G3"], 3]], 0.5)]
    ]);
  };

  DEMOS["blend-or-rub"] = function (root) {
    var p = piano(root), S = { type: "sawtooth", cutoff: 1800, level: 0.14, sustain: 1, release: 0.2 };
    function two(a, b) { return sequence(p, [[[a, b], 3]], 0.6, S); }
    examples(root, [["Octave", two("C3", "C4")], ["Fifth", two("C3", "G3")], ["Major third", two("C3", "E3")],
      ["Tritone", two("C3", "F#3")], ["Next-door keys", two("C3", "C#3")]]);
  };

  DEMOS["tension"] = function (root) {
    var p = piano(root), sus = ["C3", "F3", "G3"], c = ["C3", "E3", "G3"];
    examples(root, [["Tension only (Csus4)", sequence(p, [[sus, 4]], 0.5)], ["Tension, then release", sequence(p, [[sus, 3], [c, 4]], 0.5)],
      ["A scale that stops on B", sequence(p, ["C3", "D3", "E3", "F3", "G3", "A3", "B3"].map(function (n) { return [[n], 1]; }), 0.35)],
      ["The same scale, finished", sequence(p, SCALES.major.map(function (n) { return [[n], n === "C4" ? 3 : 1]; }), 0.35)]]);
  };

  var TRIADS = {
    C: ["C3", "E3", "G3"], Dm: ["D3", "F3", "A3"], Em: ["E3", "G3", "B3"], F: ["F2", "A2", "C3"], G: ["G2", "B2", "D3"], Am: ["A2", "C3", "E3"],
    Fmaj7: ["F2", "A2", "C3", "E3"], Em7: ["E2", "G2", "B2", "D3"], Dm7: ["D2", "F2", "A2", "C3"], Cmaj7: ["C2", "E2", "G2", "B2"]
  };
  DEMOS["progressions"] = function (root) {
    var list = [["The pop four", ["C", "G", "Am", "F"]], ["The sad four", ["Am", "F", "C", "G"]], ["Minor drive", ["Am", "G", "F", "G"]],
      ["Epic minor", ["Am", "F", "G", "Em"]], ["Two-chord vamp", ["Am", "G", "Am", "G"]], ["Jazzy lo-fi", ["Fmaj7", "Em7", "Dm7", "Cmaj7"]]];
    var chosen = list[0][1], names = el("div", { class: "demo-count wide" }), p;
    function draw() { names.innerHTML = ""; chosen.forEach(function (c) { names.appendChild(el("span", { text: c })); }); }
    draw();
    root.appendChild(playButton(function (done) {
      var s = begin(function () { draw(); p.clear(); done(); });
      loop(s, function () { return 100; }, 64, function (step, t, len) {
        if (step % 16) return;
        var i = step / 16, notes = TRIADS[chosen[i]].map(midi);
        notes.forEach(function (n) { tone(s.bus, n, t, len * 15.5, KEYS); });
        tone(s.bus, notes[0] - 12, t, len * 15.5, BASS);
        p.flash(s, notes, t, len * 15.5);
        visual(s, t, function () { Array.prototype.forEach.call(names.children, function (x, j) { x.classList.toggle("lit", j === i); }); });
      });
    }));
    root.appendChild(pick(list, function (v) { chosen = v; draw(); }, 0));
    root.appendChild(names);
    p = piano(root);
  };

  DEMOS["melody"] = function (root) {
    var p = piano(root), q = [[["E4"], 1], [["D4"], 1], [["C4"], 2], [["A3"], 1], [["C4"], 1], [["D4"], 2]];
    var a = [[["E4"], 1], [["D4"], 1], [["C4"], 2], [["A3"], 1], [["C4"], 1], [["A3"], 3]];
    examples(root, [["The question", sequence(p, q, 0.45)], ["Question and answer", sequence(p, q.concat(a), 0.45)],
      ["All steps", sequence(p, ["A3", "B3", "C4", "D4", "C4", "B3", "A3"].map(function (n) { return [[n], 1]; }), 0.4)],
      ["Steps with one leap", sequence(p, ["A3", "B3", "C4", "A4", "G4", "E4", "D4", "A3"].map(function (n) { return [[n], 1]; }), 0.4)]]);
  };

  DEMOS["note-length"] = function (root) {
    var chords = [TRIADS.Am, TRIADS.Am, TRIADS.F, TRIADS.F, TRIADS.C, TRIADS.C, TRIADS.G, TRIADS.G];
    var S = { type: "sawtooth", cutoff: 1500, level: 0.1, decay: 0.5, sustain: 0.8, release: 0.06 };
    function play(hold) { return sequence(NO_PIANO, chords.map(function (c) { return [c, 1, hold]; }), 0.5, S); }
    examples(root, [["Short (staccato)", play(0.25)], ["Long (legato)", play(1)]]);
  };

  /* ---------------- Synth ---------------- */

  DEMOS["synth"] = function (root) {
    var START = { wave: "sawtooth", cutoff: 55, res: 1, a: 0, d: 0.4, s: 0.7, r: 0.15, lfo: 0, rate: 3, glide: 0, oct: 0 };
    var v = Object.assign({}, START), live = null, controls = {}, picture;
    function cut() { return 80 * Math.pow(100, v.cutoff / 100); }
    function apply() {
      if (!live) return;
      var t = ctx.currentTime;
      live.f.frequency.setTargetAtTime(cut(), t, 0.02);
      live.f.Q.setTargetAtTime(v.res, t, 0.02);
      live.depth.gain.setTargetAtTime(v.lfo * 24, t, 0.02);
      live.lfo.frequency.setTargetAtTime(v.rate, t, 0.02);
    }
    root.appendChild(playButton(function (done) {
      var s = begin(function () { live = null; done(); });
      live = { f: ctx.createBiquadFilter(), lfo: ctx.createOscillator(), depth: ctx.createGain(), last: null };
      live.f.type = "lowpass"; live.lfo.connect(live.depth); live.depth.connect(live.f.detune); live.lfo.start(); live.f.connect(s.bus);
      live.f.frequency.value = cut(); live.f.Q.value = v.res; live.depth.gain.value = v.lfo * 24; live.lfo.frequency.value = v.rate;
      var line = ["A2", null, "C3", null, "E3", null, "G3", null];
      loop(s, function () { return 100; }, 32, function (step, t, len) {
        var n = line[Math.floor(step / 4)];
        if (step % 4 || !n) return;
        var note = midi(n) + 12 * v.oct, dur = len * 5, end = t + Math.max(dur, v.a + 0.02);
        var o = ctx.createOscillator(), g = ctx.createGain();
        o.type = v.wave;
        o.frequency.setValueAtTime(hz(v.glide && live.last !== null ? live.last : note), t);
        if (v.glide) o.frequency.exponentialRampToValueAtTime(hz(note), t + v.glide);
        live.last = note;
        g.gain.setValueAtTime(0.0008, t);
        g.gain.linearRampToValueAtTime(0.28, t + 0.005 + v.a);
        g.gain.setTargetAtTime(Math.max(0.0005, 0.28 * v.s), t + 0.005 + v.a, v.d / 3);
        g.gain.setTargetAtTime(0.0001, end, (0.02 + v.r) / 3);
        o.connect(g); g.connect(live.f); o.start(t); o.stop(end + v.r * 2 + 0.1);
      });
      picture(s);
    }));
    var waves = [["Sine", "sine"], ["Triangle", "triangle"], ["Square", "square"], ["Saw", "sawtooth"]];
    var wavePick = pick(waves, function (w) { v.wave = w; }, 3);
    root.appendChild(wavePick);
    function add(key, label, min, max, step, show) {
      controls[key] = slider(label, min, max, v[key], step, show, function (x) { v[key] = x; apply(); });
      return controls[key];
    }
    var pct = function (x) { return Math.round(x * 100) + "%"; }, sec = function (x) { return x.toFixed(2) + " s"; };
    root.appendChild(el("div", { class: "demo-cols" }, [
      add("cutoff", "Cutoff", 0, 100, 1, function (x) { return x < 35 ? "dark" : x > 70 ? "bright" : "medium"; }),
      add("res", "Resonance", 0, 22, 0.5, function (x) { return pct(x / 22); }),
      add("a", "Attack", 0, 1, 0.01, sec), add("d", "Decay", 0.02, 1.2, 0.01, sec),
      add("s", "Sustain", 0, 1, 0.01, pct), add("r", "Release", 0.02, 1.5, 0.01, sec),
      add("lfo", "LFO amount", 0, 100, 1, function (x) { return x + "%"; }), add("rate", "LFO speed", 0.3, 10, 0.1, function (x) { return x.toFixed(1) + " per s"; }),
      add("glide", "Glide", 0, 0.4, 0.01, sec)
    ]));
    root.appendChild(el("p", { class: "demo-hint", text: "Or start from a ready-made shape, then look at which sliders moved:" }));
    var shapes = {
      "Plain": {}, "Bass": { cutoff: 28, oct: -1, d: 0.3, s: 0.8, r: 0.05 }, "Pluck": { cutoff: 70, d: 0.18, s: 0, r: 0.12 },
      "Pad": { cutoff: 42, a: 0.5, s: 0.9, r: 1.2 }, "Lead": { wave: "square", cutoff: 85, oct: 1, glide: 0.08, s: 0.8 },
      "Wobble": { cutoff: 40, res: 8, lfo: 85, rate: 5, s: 1, oct: -1 }
    };
    root.appendChild(pick(Object.keys(shapes).map(function (k) { return [k, k]; }), function (k) {
      var t = Object.assign({}, START, shapes[k]);
      v.oct = t.oct;
      Object.keys(controls).forEach(function (c) { controls[c].set(t[c]); });
      waves.forEach(function (w, i) { if (w[1] === t.wave) wavePick.children[i].click(); });
    }, 0));
    picture = scope(root);
  };

  /* ---------------- Audio and sampling ---------------- */

  var voiceBuffer = null;
  /* A made-up "ah": a buzzy tone at A2 shaped by the peaks of an open vowel. */
  function voice() {
    if (voiceBuffer) return voiceBuffer;
    var rate = ctx.sampleRate, len = Math.floor(rate * 0.7), base = hz(midi("A2"));
    voiceBuffer = ctx.createBuffer(1, len, rate);
    var d = voiceBuffer.getChannelData(0), peaks = [[730, 90, 1], [1090, 110, 0.6], [2440, 160, 0.25]], h = [];
    for (var k = 1; k * base < 4000; k++) {
      var f = k * base, amp = 0.04;
      peaks.forEach(function (p) { amp += p[2] * Math.exp(-Math.pow((f - p[0]) / (p[1] * 1.6), 2)); });
      h.push([f, amp / Math.sqrt(k)]);
    }
    for (var i = 0; i < len; i++) {
      var t = i / rate, wob = 0.0012 * Math.sin(2 * Math.PI * 5.5 * t), y = 0;
      for (var j = 0; j < h.length; j++) y += h[j][1] * Math.sin(2 * Math.PI * h[j][0] * (t + wob * 0.2));
      d[i] = y * 0.35 * Math.min(1, t / 0.03) * Math.min(1, (0.7 - t) / 0.15);
    }
    return voiceBuffer;
  }
  function chop(out, t, semis, from, dur) {
    var src = ctx.createBufferSource(), g = ctx.createGain();
    src.buffer = voice(); src.playbackRate.value = Math.pow(2, semis / 12);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.8, t + 0.005);
    if (dur) { g.gain.setValueAtTime(0.8, t + dur - 0.01); g.gain.linearRampToValueAtTime(0, t + dur); }
    src.connect(g); g.connect(out);
    src.start(t, from || 0); src.stop(t + (dur || 1.5));
  }
  DEMOS["chops"] = function (root) {
    examples(root, [
      ["The original “ah”", function (s, t) { chop(s.bus, t, 0); return 0.9; }],
      ["An octave up", function (s, t) { chop(s.bus, t, 12); return 0.6; }],
      ["An octave down", function (s, t) { chop(s.bus, t, -12); return 1.5; }],
      ["Played as a melody", function (s, t) {
        [0, 3, 5, 7, 5, 3, 0].forEach(function (n, i) { chop(s.bus, t + i * 0.32, n, 0.02, 0.3); }); return 2.4;
      }],
      ["Chopped into a rhythm", function (s, t) {
        [0, 3, 6, 8, 11, 14, 16, 19, 22, 24, 27, 30].forEach(function (x) { chop(s.bus, t + x * 0.125, x % 8 === 6 ? 7 : 0, 0.05, 0.1); });
        for (var b = 0; b < 8; b++) DRUM.kick(s.bus, t + b * 0.5, 0.7);
        return 4;
      }]
    ]);
  };
  /* Module 07's extras on top of arrangement(): the vocal chop and the ear candy. */
  function extras(out, pos, t, len) {
    var bar = Math.floor(pos / 16) + 1, q = pos % 16;
    if (out.Chop && ((bar >= 17 && bar < 25) || (bar >= 57 && bar < 65))) {
      [[2, 7], [5, 7], [8, 5], [12, 3]].forEach(function (n) { if (n[0] === q) chop(out.Chop, t, n[1], 0.02, len * 1.7); });
    }
    if (!out.Candy) return;
    if (q === 0 && (bar === 9 || bar === 33)) burst(out.Candy, t, "highpass", 5000, 0.5, 1.6);
    if (q === 12 && bar >= 49 && bar < 57 && bar % 2) thump(out.Candy, t, 900, 620, 0.5, 0.09);
    if (q === 0 && bar === 32) {
      var n = noise(), f = band("bandpass", 1200, 0, 0.7), g = gainNode(0);
      f.frequency.setValueAtTime(900, t); f.frequency.exponentialRampToValueAtTime(6000, t + len * 16);
      g.gain.setValueAtTime(0.001, t); g.gain.exponentialRampToValueAtTime(0.45, t + len * 15.8);
      g.gain.linearRampToValueAtTime(0, t + len * 16);
      n.connect(f); f.connect(g); g.connect(out.Candy); n.start(t); n.stop(t + len * 16);
    }
  }
  /* Loop a few bars of the finished song. places: [[label, first bar, bars], ...].
   * connect(session) returns { out: one output per part, step: optional fn(bar, sixteenth, time, len) }. */
  function songPlayer(root, places, connect) {
    var place = places[0];
    root.appendChild(playButton(function (done) {
      var s = begin(done), wires = connect(s), pos = 0, was = null;
      loop(s, function () { return 120; }, 16, function (step, t, len) {
        if (was !== place) { was = place; pos = 0; }
        var at = (place[1] - 1) * 16 + pos;
        if (wires.step) wires.step(Math.floor(at / 16) + 1, at % 16, t, len);
        arrangement(wires.out, at, t, len);
        extras(wires.out, at, t, len);
        pos = (pos + 1) % (place[2] * 16);
      });
    }));
    if (places.length > 1) root.appendChild(pick(places.map(function (p) { return [p[0], p]; }), function (p) { place = p; }, 0));
  }
  /* A row of on/off switches: onSwitch(key, on). items: [[label, key], ...] */
  function switches(root, items, on, onSwitch) {
    root.appendChild(row(items.map(function (x) {
      return toggle(x[0], on[x[1]], function (v) { on[x[1]] = v; onSwitch(x[1], v); });
    })));
  }
  var TRACKS = PARTS.concat("Pad", "Chop", "Candy");
  function glideTo(node, v) { if (node) node.gain.setTargetAtTime(v, ctx.currentTime, 0.02); }

  DEMOS["track-chop"] = function (root) {
    var on = { Chop: true, Candy: true }, gains = {};
    songPlayer(root, [["Verse (bars 17 to 24)", 17, 8], ["Into the drop (bars 31 to 34)", 31, 4], ["Breakdown (bars 49 to 52)", 49, 4]], function (s) {
      var out = {};
      TRACKS.forEach(function (p) { out[p] = s.bus; });
      ["Chop", "Candy"].forEach(function (p) { gains[p] = gainNode(on[p] ? 1 : 0); gains[p].connect(s.bus); out[p] = gains[p]; });
      return { out: out };
    });
    switches(root, [["Vocal chop", "Chop"], ["Ear candy", "Candy"]], on, function (k, v) { glideTo(gains[k], v ? 1 : 0); });
  };

  DEMOS["fades"] = function (root) {
    function cut(fade) {
      return function (s, t) {
        for (var i = 0; i < 6; i++) {
          var o = ctx.createOscillator(), g = ctx.createGain(), at = t + i * 0.4;
          o.frequency.value = 110; o.connect(g); g.connect(s.bus); o.start(t);
          g.gain.setValueAtTime(0, t);
          if (fade) { g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(0.5, at + 0.012); g.gain.setValueAtTime(0.5, at + 0.238); g.gain.linearRampToValueAtTime(0, at + 0.25); }
          else { g.gain.setValueAtTime(0.5, at + 0.0023); g.gain.setValueAtTime(0, at + 0.2523); }
          o.stop(at + 0.3);
        }
        return 2.5;
      };
    }
    examples(root, [["Hard cuts (clicks)", cut(false)], ["Short fades (clean)", cut(true)]]);
  };

  /* ---------------- Effects: off and on ---------------- */

  function impulse(secs) {
    var len = Math.floor(ctx.sampleRate * secs), b = ctx.createBuffer(2, len, ctx.sampleRate);
    for (var c = 0; c < 2; c++) {
      var d = b.getChannelData(c);
      for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.6);
    }
    return b;
  }
  function gainNode(v) { var g = ctx.createGain(); g.gain.value = v; return g; }
  function band(type, f, gain, q) {
    var b = ctx.createBiquadFilter();
    b.type = type; b.frequency.value = f; b.gain.value = gain || 0; if (q) b.Q.value = q;
    return b;
  }
  function chain(nodes) { for (var i = 1; i < nodes.length; i++) nodes[i - 1].connect(nodes[i]); return { in: nodes[0], out: nodes[nodes.length - 1] }; }

  /* Each effect returns { in, out, dry }: dry is how much of the clean sound stays when it is on. */
  var EFFECTS = {
    reverb: ["Reverb", "keys", "Space", function () { var c = ctx.createConvolver(); c.buffer = impulse(2.2); return Object.assign(chain([c, gainNode(0.9)]), { dry: 0.8 }); }],
    delay: ["Delay", "keys", "Space and timing", function () {
      var d = ctx.createDelay(1), fb = gainNode(0.45); d.delayTime.value = 0.375; d.connect(fb); fb.connect(d);
      return Object.assign(chain([gainNode(0.6), d, gainNode(1)]), { dry: 1 });
    }],
    eq: ["EQ", "song", "Tone", function () { return Object.assign(chain([band("highpass", 700), band("lowpass", 2600), gainNode(1.6)]), { dry: 0 }); }],
    compressor: ["Compression", "drums", "Dynamics", function () {
      var c = ctx.createDynamicsCompressor(); c.threshold.value = -38; c.ratio.value = 10; c.attack.value = 0.012; c.release.value = 0.12;
      return Object.assign(chain([c, gainNode(0.75)]), { dry: 0 });
    }],
    distortion: ["Distortion", "bass", "Tone", function () { return Object.assign(chain([gainNode(3), shaper(4, false), band("lowpass", 4500), gainNode(0.28)]), { dry: 0.2 }); }],
    sidechain: ["Sidechain", "pump", "Dynamics", null]
  };
  DEMOS["effects"] = function (root) {
    var key = "reverb", on = false, wet = null, dry = null, fx = null, playing = false;
    var kind = el("p", { class: "demo-hint" });
    function describe() { kind.textContent = EFFECTS[key][0] + " changes: " + EFFECTS[key][2].toLowerCase() + "."; }
    function set() {
      if (!playing || !wet) return;
      wet.gain.setTargetAtTime(on ? 1 : 0, ctx.currentTime, 0.02);
      dry.gain.setTargetAtTime(on ? fx.dry : 1, ctx.currentTime, 0.02);
    }
    function start(done) {
      var s = begin(function () { playing = false; wet = null; done(); }), src = gainNode(1), source = EFFECTS[key][1];
      playing = true;
      if (EFFECTS[key][3]) {
        fx = EFFECTS[key][3](); wet = gainNode(on ? 1 : 0); dry = gainNode(on ? fx.dry : 1);
        src.connect(dry); dry.connect(s.bus); src.connect(fx.in); fx.out.connect(wet); wet.connect(s.bus);
      } else src.connect(s.bus);
      var duck = gainNode(1); duck.connect(s.bus);
      loop(s, function () { return 120; }, 64, function (step, t, len) {
        var bar = Math.floor(step / 16), q = step % 16;
        if (source === "song") songStep({ Drums: src, Bass: src, Chords: src, Melody: src }, step, t, len);
        if (source === "keys" && (q === 0 || q === 6)) CHORDS[bar].forEach(function (n) { tone(src, midi(n) + 12, t, len * 1.5, { type: "triangle", level: 0.2, decay: 0.2, sustain: 0.3, release: 0.08 }); });
        if (source === "drums") {
          if (q === 0 || q === 10) DRUM.kick(src, t, 0.95);
          if (q === 4 || q === 12) DRUM.snare(src, t, 0.9);
          if (q % 2 === 0) DRUM.hat(src, t, q % 4 ? 0.25 : 0.6);
        }
        if (source === "bass" && q % 4 !== 3) tone(src, midi(ROOTS[bar]), t, len * 0.9, BASS);
        if (source === "pump") {
          if (q % 4 === 0) {
            DRUM.kick(s.bus, t, 0.9);
            if (on) { duck.gain.setValueAtTime(0.08, t); duck.gain.linearRampToValueAtTime(1, t + len * 3.4); }
            else duck.gain.setValueAtTime(1, t);
          }
          if (q === 0) CHORDS[bar].forEach(function (n) { tone(duck, midi(n), t, len * 15.5, Object.assign({}, SOFT, { level: 0.12 })); });
        }
      });
    }
    var play = playButton(start);
    var power = toggle("Effect: off", false, function (v) { on = v; power.textContent = "Effect: " + (v ? "ON" : "off"); set(); });
    root.appendChild(pick(Object.keys(EFFECTS).map(function (k) { return [EFFECTS[k][0], k]; }), function (k) {
      var was = playing;
      if (was) stopAll();
      key = k; describe();
      if (was) play.click();
    }, 0));
    root.appendChild(row([play, power]));
    root.appendChild(kind);
    describe();
  };

  DEMOS["track-fx"] = function (root) {
    var on = { grit: false, echo: false, room: false, pump: false }, wet = {}, dry = null;
    songPlayer(root, [["Drop", 33, 8], ["Verse with the voice", 17, 8], ["Breakdown", 49, 8]], function (s) {
      var out = {}, duck = gainNode(1), room = EFFECTS.reverb[3](), echo = EFFECTS.delay[3](), grit = EFFECTS.distortion[3]();
      TRACKS.forEach(function (p) { out[p] = gainNode(1); if (p !== "Pad" && p !== "Bass") out[p].connect(s.bus); });
      Object.keys(on).forEach(function (k) { wet[k] = gainNode(on[k] ? 1 : 0); wet[k].connect(s.bus); });
      out.Melody.connect(echo.in); echo.out.connect(wet.echo);
      dry = gainNode(on.grit ? 0.3 : 1); out.Bass.connect(dry); dry.connect(s.bus);
      out.Bass.connect(grit.in); grit.out.connect(wet.grit);
      out.Pad.connect(duck); duck.connect(s.bus); duck.connect(room.in); out.Chop.connect(room.in); room.out.connect(wet.room);
      return { out: out, step: function (bar, q, t, len) {
        // The kick pushes the pad down, but only where the drums play.
        var drums = SONG[sectionAt(bar)][2].indexOf("Drums") >= 0 && !(bar === 32 && q > 4);
        if (q % 4) return;
        if (on.pump && drums) { duck.gain.setValueAtTime(0.08, t); duck.gain.linearRampToValueAtTime(1, t + len * 3.4); }
        else duck.gain.setValueAtTime(1, t);
      } };
    });
    switches(root, [["Warm bass", "grit"], ["Melody echo", "echo"], ["Shared room", "room"], ["Pad pump", "pump"]], on, function (k, v) {
      glideTo(wet[k], v ? 1 : 0);
      if (k === "grit") glideTo(dry, v ? 0.3 : 1);
    });
  };

  // Two mixes of the course track: [level in dB, pan, low cut in Hz] for each part.
  var MIXES = {
    before: { Drums: [-9, 0, 20], Bass: [1, 0, 20], Chords: [5, 0, 20], Melody: [-9, 0, 20], Pad: [7, 0, 20], Chop: [-10, 0, 20], Candy: [0, 0, 20] },
    after: { Drums: [0, 0, 20], Bass: [-2, 0, 20], Chords: [-3, -0.35, 180], Melody: [1, 0, 20], Pad: [-3, 0, 260], Chop: [-4, 0.35, 180], Candy: [-5, 0, 20] }
  };
  DEMOS["track-mix"] = function (root) {
    var mix = "before", strips = {};
    songPlayer(root, [["Drop", 33, 8], ["Verse", 17, 8]], function (s) {
      var out = {};
      TRACKS.forEach(function (p) {
        var m = MIXES[mix][p], c = { cut: band("highpass", m[2]), gain: gainNode(db(m[0])), pan: ctx.createStereoPanner() };
        c.pan.pan.value = m[1];
        chain([c.cut, c.gain, c.pan, s.bus]);
        strips[p] = c; out[p] = c.cut;
      });
      return { out: out };
    });
    root.appendChild(pick([["Before the mix", "before"], ["After the mix", "after"]], function (k) {
      mix = k;
      Object.keys(strips).forEach(function (p) {
        var m = MIXES[k][p], now = ctx.currentTime;
        strips[p].gain.gain.setTargetAtTime(db(m[0]), now, 0.03);
        strips[p].pan.pan.setTargetAtTime(m[1], now, 0.03);
        strips[p].cut.frequency.setTargetAtTime(m[2], now, 0.03);
      });
    }, 0));
  };

  /* ---------------- Start ---------------- */

  function init() {
    document.querySelectorAll(".demo[data-demo]").forEach(function (box) {
      if (box.dataset.ready) return;
      box.dataset.ready = "1";
      var body = box.querySelector(".demo-body"), make = DEMOS[box.dataset.demo];
      body.innerHTML = "";
      if (!make || !(window.AudioContext || window.webkitAudioContext)) {
        body.textContent = "This browser cannot play the demo.";
        return;
      }
      make(body);
    });
  }
  window.addEventListener("pagehide", stopAll);
  window.courseDemos = { // used by the browser test in scripts/test_demos.js
    level: function () {
      if (!meter) return 0;
      var d = new Float32Array(meter.fftSize), m = 0;
      meter.getFloatTimeDomainData(d);
      d.forEach(function (x) { m = Math.max(m, Math.abs(x)); });
      return m;
    },
    stop: stopAll
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
