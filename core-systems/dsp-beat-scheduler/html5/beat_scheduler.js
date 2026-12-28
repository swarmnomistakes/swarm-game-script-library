// Swarm Game Script Library | Beat Grid Scheduler (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register step events with schedule(tick, label) and call poll(currentTime, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var TempoGrid = root.TempoGrid || (typeof require === "function" ? require("./tempo_grid.js") : null) || (function () {
  function TempoGrid(bpm, ppq, beatsPerBar, swing) {
    this.bpm = Math.max(20, Math.min(400, bpm || 120));
    this.ppq = Math.max(1, ppq || 96);
    this.beatsPerBar = Math.max(1, beatsPerBar || 4);
    this.swing = Math.max(0, Math.min(0.5, swing || 0));
  }
  TempoGrid.prototype.secondsPerTick = function () { return (60 / this.bpm) / this.ppq; };
  TempoGrid.prototype.tickToSeconds = function (tick) {
    var beatSec = 60 / this.bpm;
    var beatIdx = Math.floor(tick / this.ppq);
    var frac = (tick - beatIdx * this.ppq) / this.ppq;
    var swungFrac = frac;
    if (this.swing > 0) {
      swungFrac = frac <= 0.5
        ? frac * (1 + this.swing)
        : 0.5 * (1 + this.swing) + (frac - 0.5) * (1 - this.swing);
    }
    return (beatIdx + swungFrac) * beatSec;
  };
  TempoGrid.prototype.formatPosition = function (tick) {
    var t = Math.max(0, Math.floor(tick));
    var barTicks = this.ppq * this.beatsPerBar;
    var bar = Math.floor(t / barTicks) + 1;
    var rem = t % barTicks;
    var beat = Math.floor(rem / this.ppq) + 1;
    var sub = rem % this.ppq;
    return bar + ":" + beat + ":" + (sub < 10 ? "0" : "") + sub;
  };
    return TempoGrid;
  })();
  function BeatScheduler(bpm, ppq, beatsPerBar, swing) {
    this.grid = new TempoGrid(bpm, ppq, beatsPerBar, swing);
    this.bpm = this.grid.bpm;
    this.ppq = this.grid.ppq;
    this.beatsPerBar = this.grid.beatsPerBar;
    this.swing = this.grid.swing;
    this._events = [];
  }
  BeatScheduler.prototype.tickToSeconds = function (tick) {
    this.grid.bpm = this.bpm;
    this.grid.ppq = this.ppq;
    this.grid.beatsPerBar = this.beatsPerBar;
    this.grid.swing = this.swing;
    return this.grid.tickToSeconds(tick);
  };
  BeatScheduler.prototype.schedule = function (tick, label, payload) {
    var t = Math.max(0, Math.floor(tick));
    this._events.push({ tick: t, time: this.tickToSeconds(t), label: String(label), payload: payload, fired: false });
    this._events.sort(function (a, b) { return a.time - b.time; });
  };
  BeatScheduler.prototype.poll = function (currentTime, lookahead) {
    var end = Number(currentTime) + Math.max(0, lookahead === undefined ? 0.05 : lookahead);
    var due = [];
    for (var i = 0; i < this._events.length; i += 1) {
      var ev = this._events[i];
      if (!ev.fired && ev.time <= end) { ev.fired = true; due.push(ev); }
    }
    return due;
  };
  root.BeatScheduler = BeatScheduler;
  if (typeof module !== "undefined" && module.exports) module.exports = BeatScheduler;
})(typeof globalThis !== "undefined" ? globalThis : this);
