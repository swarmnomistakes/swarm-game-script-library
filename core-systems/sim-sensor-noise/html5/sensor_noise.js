// Swarm Game Script Library | Sensor Noise Emulator (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into sample(groundTruth, dt).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function SensorNoise(options) {
    var opts = options || {};
    this._state = ((opts.seed === undefined ? 1337 : opts.seed) >>> 0) || 1;
    this.stdDev = Math.max(0, opts.stdDev === undefined ? 0.05 : opts.stdDev);
    this.driftRate = opts.driftRate || 0;
    this.dropoutProb = Math.max(0, Math.min(1, opts.dropoutProb || 0));
    this.stepSize = Math.max(0, opts.stepSize || 0);
    this.minVal = opts.minVal === undefined ? -1e9 : opts.minVal;
    this.maxVal = opts.maxVal === undefined ? 1e9 : opts.maxVal;
    this.bias = 0;
  }
  SensorNoise.prototype._u = function () {
    this._state = (Math.imul(1664525, this._state) + 1013904223) >>> 0;
    return (this._state + 1) / 4294967297;
  };
  SensorNoise.prototype.sample = function (groundTruth, dt) {
    this.bias += this.driftRate * (dt === undefined ? 0.01 : dt);
    if (this.dropoutProb > 0 && this._u() < this.dropoutProb) return null;
    var u1 = Math.max(1e-12, this._u());
    var u2 = this._u();
    var z = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
    var val = groundTruth + this.bias + z * this.stdDev;
    if (this.stepSize > 0) val = Math.round(val / this.stepSize) * this.stepSize;
    return Math.max(this.minVal, Math.min(this.maxVal, val));
  };
  root.SensorNoise = SensorNoise;
  if (typeof module !== "undefined" && module.exports) module.exports = SensorNoise;
})(typeof globalThis !== "undefined" ? globalThis : this);
