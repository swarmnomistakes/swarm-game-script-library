// Swarm Game Script Library | Beat Grid Scheduler Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register step events with schedule(tick, label) and call poll(currentTime, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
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
  root.TempoGrid = TempoGrid;
  if (typeof module !== "undefined" && module.exports) module.exports = TempoGrid;
})(typeof globalThis !== "undefined" ? globalThis : this);
