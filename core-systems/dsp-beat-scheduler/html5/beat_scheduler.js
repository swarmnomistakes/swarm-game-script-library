// Swarm Game Script Library | Beat Grid Scheduler (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register step events by tick offset and call poll(current_time, lookahead) each frame or audio block.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function BeatScheduler(bpm, ppq, beatsPerBar, swing) {
    this.bpm = Math.max(20, Math.min(400, bpm || 120));
    this.ppq = Math.max(1, ppq || 96);
    this.beatsPerBar = Math.max(1, beatsPerBar || 4);
    this.swing = Math.max(0, Math.min(0.5, swing || 0));
    this._events = [];
  }
  BeatScheduler.prototype.tickToSeconds = function (tick) {
    var spt = (60 / this.bpm) / this.ppq;
    return tick * spt;
  };
  BeatScheduler.prototype.schedule = function (tick, label, payload) {
    var t = Math.max(0, Math.floor(tick));
    this._events.push({ tick: t, time: this.tickToSeconds(t), label: String(label), payload: payload || null, fired: false });
    this._events.sort(function (a, b) { return a.time - b.time; });
  };
  BeatScheduler.prototype.poll = function (currentTime, lookahead) {
    var end = currentTime + Math.max(0, lookahead || 0.05);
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
