// Swarm Game Script Library | Limiter and Soft Clipper Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through process(sample).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var GainMath = {
    dbToLinear: function (db) { return Math.pow(10, db / 20); },
    linearToDb: function (val) { return 20 * Math.log10(Math.max(1e-9, Math.abs(val))); },
    softClipTanh: function (x, drive) { return Math.tanh(x * Math.max(0.01, drive || 1)); },
    softClipCubic: function (x, drive) {
      var u = Math.max(-1, Math.min(1, x * Math.max(0.01, drive || 1)));
      return 1.5 * (u - (u * u * u) / 3);
    },
    rms: function (samples) {
      if (!samples || !samples.length) return 0;
      var sum = 0;
      for (var i = 0; i < samples.length; i += 1) sum += samples[i] * samples[i];
      return Math.sqrt(sum / samples.length);
    }
  };
  root.GainMath = GainMath;
  if (typeof module !== "undefined" && module.exports) module.exports = GainMath;
})(typeof globalThis !== "undefined" ? globalThis : this);
