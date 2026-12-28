// Swarm Game Script Library | PID Controller Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call update(setpoint, measurement, dt) each fixed tick. Call reset() to restore the initial state.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function PidGains(kp, ki, kd, outMin, outMax) {
    this.kp = Math.max(0, kp === undefined ? 1.0 : kp);
    this.ki = Math.max(0, ki === undefined ? 0.0 : ki);
    this.kd = Math.max(0, kd === undefined ? 0.0 : kd);
    this.outMin = outMin === undefined ? -1.0 : outMin;
    this.outMax = Math.max(this.outMin, outMax === undefined ? 1.0 : outMax);
  }
  PidGains.prototype.clampOutput = function (value) {
    return Math.max(this.outMin, Math.min(this.outMax, Number(value)));
  };
  PidGains.prototype.isValid = function () {
    return this.kp >= 0 && this.ki >= 0 && this.kd >= 0 && this.outMax >= this.outMin;
  };
  PidGains.stepMetrics = function (samples, target) {
    if (!samples || !samples.length) return { overshoot: 0, steadyError: 0, peak: 0 };
    var peak = samples[0];
    for (var i = 1; i < samples.length; i += 1) {
      if (samples[i] > peak) peak = samples[i];
    }
    return { overshoot: Math.max(0, peak - target), steadyError: target - samples[samples.length - 1], peak: peak };
  };
  root.PidGains = PidGains;
  if (typeof module !== "undefined" && module.exports) module.exports = PidGains;
})(typeof globalThis !== "undefined" ? globalThis : this);
