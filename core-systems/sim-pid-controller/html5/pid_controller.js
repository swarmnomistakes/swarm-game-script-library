// Swarm Game Script Library | PID Controller (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure Kp, Ki, Kd gains and output limits, then call update(setpoint, measurement, dt) each fixed tick.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function PidController(gains, integralLimit, derivativeAlpha) {
    this.gains = gains || (root.PidGains ? new root.PidGains() : { kp: 1, ki: 0, kd: 0, clampOutput: function (v) { return Math.max(-1, Math.min(1, v)); } });
    this.integralLimit = Math.max(0, integralLimit === undefined ? 10.0 : integralLimit);
    this.derivativeAlpha = Math.max(0, Math.min(1, derivativeAlpha === undefined ? 0.25 : derivativeAlpha));
    this.reset();
  }
  PidController.prototype.reset = function () {
    this._integral = 0;
    this._prevMeasurement = null;
    this._filteredDerivative = 0;
    this.lastOutput = 0;
  };
  PidController.prototype.update = function (setpoint, measurement, dt) {
    if (dt <= 0) return this.lastOutput;
    var error = setpoint - measurement;
    this._integral = Math.max(-this.integralLimit, Math.min(this.integralLimit, this._integral + error * dt));
    var rawD = this._prevMeasurement === null ? 0 : -(measurement - this._prevMeasurement) / dt;
    this._prevMeasurement = measurement;
    this._filteredDerivative = (1 - this.derivativeAlpha) * this._filteredDerivative + this.derivativeAlpha * rawD;
    var rawOut = this.gains.kp * error + this.gains.ki * this._integral + this.gains.kd * this._filteredDerivative;
    this.lastOutput = this.gains.clampOutput(rawOut);
    return this.lastOutput;
  };
  root.PidController = PidController;
  if (typeof module !== "undefined" && module.exports) module.exports = PidController;
})(typeof globalThis !== "undefined" ? globalThis : this);
