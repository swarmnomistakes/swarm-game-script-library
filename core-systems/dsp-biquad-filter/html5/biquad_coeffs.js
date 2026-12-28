// Swarm Game Script Library | Biquad Filter Math Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the filter with configure(mode, cutoffHz, q, sampleRate), then pass PCM samples through process(x).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var BiquadCoeffs = {
    compute: function (mode, cutoffHz, q, sampleRate) {
      var sr = Math.max(1, sampleRate || 44100);
      var fc = Math.max(10, Math.min(sr * 0.45, cutoffHz || 1000));
      var qVal = Math.max(0.1, q || 0.707);
      var w0 = (2 * Math.PI * fc) / sr;
      var cosW = Math.cos(w0);
      var alpha = Math.sin(w0) / (2 * qVal);
      var b0, b1, b2;
      if (mode === "highpass") {
        b0 = (1 + cosW) * 0.5; b1 = -(1 + cosW); b2 = (1 + cosW) * 0.5;
      } else if (mode === "bandpass") {
        b0 = alpha; b1 = 0; b2 = -alpha;
      } else if (mode === "notch") {
        b0 = 1; b1 = -2 * cosW; b2 = 1;
      } else {
        b0 = (1 - cosW) * 0.5; b1 = 1 - cosW; b2 = (1 - cosW) * 0.5;
      }
      var inv = 1 / (1 + alpha);
      return { b0: b0 * inv, b1: b1 * inv, b2: b2 * inv, a1: (-2 * cosW) * inv, a2: (1 - alpha) * inv };
    }
  };
  root.BiquadCoeffs = BiquadCoeffs;
  if (typeof module !== "undefined" && module.exports) module.exports = BiquadCoeffs;
})(typeof globalThis !== "undefined" ? globalThis : this);
