// Swarm Game Script Library | Limiter and Soft Clipper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through process(sample).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function LimiterClipper(sampleRate, ceilingDb, attackMs, releaseMs, drive, softClip, clipMode) {
    this.sampleRate = Math.max(1, sampleRate || 44100);
    this.ceiling = Math.pow(10, (ceilingDb === undefined ? -1 : ceilingDb) / 20);
    this.attackCoeff = Math.exp(-1 / Math.max(1, this.sampleRate * ((attackMs || 2) / 1000)));
    this.releaseCoeff = Math.exp(-1 / Math.max(1, this.sampleRate * ((releaseMs || 60) / 1000)));
    this.drive = Math.max(0.1, drive || 1);
    this.softClip = softClip === undefined ? true : Boolean(softClip);
    this.clipMode = clipMode === "cubic" ? "cubic" : "tanh";
    this.envelope = 0;
  }
  LimiterClipper.prototype.process = function (sample) {
    var x = sample * this.drive;
    if (this.softClip) {
      if (this.clipMode === "cubic") {
        var u = Math.max(-1, Math.min(1, x));
        x = 1.5 * (u - (u * u * u) / 3);
      } else x = Math.tanh(x);
    }
    var mag = Math.abs(x);
    var c = mag > this.envelope ? this.attackCoeff : this.releaseCoeff;
    this.envelope = c * this.envelope + (1 - c) * mag;
    var gain = this.envelope <= this.ceiling ? 1 : (this.ceiling / Math.max(1e-9, this.envelope));
    return Math.max(-this.ceiling, Math.min(this.ceiling, x * gain));
  };
  root.LimiterClipper = LimiterClipper;
  if (typeof module !== "undefined" && module.exports) module.exports = LimiterClipper;
})(typeof globalThis !== "undefined" ? globalThis : this);
