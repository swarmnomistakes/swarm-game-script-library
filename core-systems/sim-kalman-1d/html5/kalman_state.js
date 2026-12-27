// Swarm Game Script Library | Kalman 1D Filter Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Initialize with process noise q and measurement noise r, then call update(measurement) each sample step.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function KalmanState(estimate, errorCov, lastGain, lastInnovation) {
    this.estimate = estimate === undefined ? 0 : Number(estimate);
    this.errorCov = Math.max(1e-9, errorCov === undefined ? 1 : Number(errorCov));
    this.lastGain = lastGain === undefined ? 0 : Number(lastGain);
    this.lastInnovation = lastInnovation === undefined ? 0 : Number(lastInnovation);
  }
  KalmanState.prototype.normalizedInnovation = function (measurementVar) {
    return Math.abs(this.lastInnovation) / Math.sqrt(Math.max(1e-9, this.errorCov + measurementVar));
  };
  KalmanState.prototype.toObject = function () {
    return {
      estimate: this.estimate,
      errorCov: this.errorCov,
      lastGain: this.lastGain,
      lastInnovation: this.lastInnovation
    };
  };
  root.KalmanState = KalmanState;
  if (typeof module !== "undefined" && module.exports) module.exports = KalmanState;
})(typeof globalThis !== "undefined" ? globalThis : this);
