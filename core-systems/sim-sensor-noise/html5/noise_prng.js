// Swarm Game Script Library | Sensor Noise Emulator Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into sample(groundTruth, dt).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function NoisePrng(seed) {
    this._state = ((seed === undefined ? 1337 : seed) >>> 0) || 1;
  }
  NoisePrng.prototype.nextUniform = function () {
    this._state = (Math.imul(1664525, this._state) + 1013904223) >>> 0;
    return (this._state + 1) / 4294967297;
  };
  NoisePrng.prototype.nextGaussian = function (mean, std) {
    var m = mean === undefined ? 0 : mean;
    var s = std === undefined ? 1 : std;
    var u1 = Math.max(1e-12, this.nextUniform());
    var u2 = this.nextUniform();
    return m + Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2) * s;
  };
  root.NoisePrng = NoisePrng;
  if (typeof module !== "undefined" && module.exports) module.exports = NoisePrng;
})(typeof globalThis !== "undefined" ? globalThis : this);
