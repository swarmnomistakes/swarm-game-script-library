// Swarm Game Script Library | Kalman 1D Filter (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Initialize with process noise q and measurement noise r, then call update(measurement) each sample step.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function Kalman1D(processVar, measurementVar, initialEstimate, initialCov) {
    this.processVar = Math.max(1e-9, processVar === undefined ? 0.01 : processVar);
    this.measurementVar = Math.max(1e-9, measurementVar === undefined ? 0.25 : measurementVar);
    this.estimate = initialEstimate === undefined ? 0 : initialEstimate;
    this.errorCov = Math.max(1e-9, initialCov === undefined ? 1 : initialCov);
    this.lastGain = 0;
    this.lastInnovation = 0;
  }
  Kalman1D.prototype.reset = function (estimate, errorCov) {
    this.estimate = estimate === undefined ? 0 : estimate;
    this.errorCov = Math.max(1e-9, errorCov === undefined ? 1 : errorCov);
    this.lastGain = 0;
    this.lastInnovation = 0;
  };
  Kalman1D.prototype.predict = function (controlDelta) {
    this.estimate += controlDelta || 0;
    this.errorCov += this.processVar;
    return this.estimate;
  };
  Kalman1D.prototype.update = function (measurement, controlDelta) {
    this.predict(controlDelta);
    var innovation = measurement - this.estimate;
    var gain = this.errorCov / (this.errorCov + this.measurementVar);
    this.estimate += gain * innovation;
    this.errorCov = Math.max(1e-9, (1 - gain) * this.errorCov);
    this.lastGain = gain;
    this.lastInnovation = innovation;
    return this.estimate;
  };
  root.Kalman1D = Kalman1D;
  if (typeof module !== "undefined" && module.exports) module.exports = Kalman1D;
})(typeof globalThis !== "undefined" ? globalThis : this);
