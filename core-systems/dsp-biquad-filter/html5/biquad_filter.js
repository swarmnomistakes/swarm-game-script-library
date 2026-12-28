// Swarm Game Script Library | Biquad Filter Math (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the filter with configure(mode, cutoffHz, q, sampleRate), then pass PCM samples through process(x).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function BiquadFilter(mode, cutoffHz, q, sampleRate) {
    this.z1 = 0;
    this.z2 = 0;
    this.configure(mode || "lowpass", cutoffHz || 1200, q || 0.707, sampleRate || 44100);
  }
  BiquadFilter.prototype.configure = function (mode, cutoffHz, q, sampleRate) {
    var sr = Math.max(1, sampleRate);
    var fc = Math.max(10, Math.min(sr * 0.45, cutoffHz));
    var w0 = (2 * Math.PI * fc) / sr;
    var cosW = Math.cos(w0);
    var alpha = Math.sin(w0) / (2 * Math.max(0.1, q));
    var b0, b1, b2;
    if (mode === "highpass") { b0 = (1 + cosW) * 0.5; b1 = -(1 + cosW); b2 = (1 + cosW) * 0.5; }
    else if (mode === "bandpass") { b0 = alpha; b1 = 0; b2 = -alpha; }
    else if (mode === "notch") { b0 = 1; b1 = -2 * cosW; b2 = 1; }
    else { b0 = (1 - cosW) * 0.5; b1 = 1 - cosW; b2 = (1 - cosW) * 0.5; }
    var inv = 1 / (1 + alpha);
    this.b0 = b0 * inv; this.b1 = b1 * inv; this.b2 = b2 * inv;
    this.a1 = (-2 * cosW) * inv; this.a2 = (1 - alpha) * inv;
  };
  BiquadFilter.prototype.reset = function () { this.z1 = 0; this.z2 = 0; };
  BiquadFilter.prototype.process = function (x) {
    var y = this.b0 * x + this.z1;
    this.z1 = this.b1 * x - this.a1 * y + this.z2;
    this.z2 = this.b2 * x - this.a2 * y;
    return y;
  };
  root.BiquadFilter = BiquadFilter;
  if (typeof module !== "undefined" && module.exports) module.exports = BiquadFilter;
})(typeof globalThis !== "undefined" ? globalThis : this);
