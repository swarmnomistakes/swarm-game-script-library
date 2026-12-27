// Swarm Game Script Library | ADSR Envelope Generator Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call trigger() on note-on, gateOff() on note-off, and step() once per audio sample to obtain gain in [0, 1].
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var AdsrCurve = {
    timeToCoeff: function (seconds, sampleRate, targetRatio) {
      var r = targetRatio === undefined ? 0.0001 : targetRatio;
      var samples = Math.max(1, seconds * sampleRate);
      return Math.exp(-Math.log((1 + r) / r) / samples);
    },
    dbToLinear: function (db) {
      return Math.pow(10, db / 20);
    },
    linearStep: function (current, target, seconds, sampleRate) {
      var delta = 1 / Math.max(1, seconds * sampleRate);
      return current < target ? Math.min(target, current + delta) : Math.max(target, current - delta);
    }
  };
  root.AdsrCurve = AdsrCurve;
  if (typeof module !== "undefined" && module.exports) module.exports = AdsrCurve;
})(typeof globalThis !== "undefined" ? globalThis : this);
