// Swarm Game Script Library | PID Controller (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call update(setpoint, measurement, dt) each fixed tick. Call reset() to restore the initial state.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function PidController(gains, integralLimit, derivativeAlpha, setpointRampRate, initialSetpoint) {
    this.gains = gains || (root.PidGains ? new root.PidGains() : { kp: 1, ki: 0, kd: 0, clampOutput: function (v) { return Math.max(-1, Math.min(1, v)); } });
    this.integralLimit = Math.max(0, integralLimit === undefined ? 10.0 : integralLimit);
    this.derivativeAlpha = Math.max(0, Math.min(1, derivativeAlpha === undefined ? 0.25 : derivativeAlpha));
    this.setpointRampRate = (setpointRampRate === undefined || setpointRampRate === null) ? null : Math.max(0, Number(setpointRampRate));
    this.initialSetpoint = initialSetpoint === undefined ? 0 : Number(initialSetpoint);
    this.reset();
  }
  PidController.prototype.reset = function () {
    this._integral = 0;
    this._prevMeasurement = null;
    this._filteredDerivative = 0;
    this.effectiveSetpoint = this.initialSetpoint;
    this.lastOutput = 0;
  };
  PidController.prototype._rampSetpoint = function (target, dt) {
    var t = Number(target);
    if (this.setpointRampRate === null || this.setpointRampRate <= 0) {
      this.effectiveSetpoint = t;
      return t;
    }
    var maxStep = this.setpointRampRate * dt;
    var diff = t - this.effectiveSetpoint;
    if (Math.abs(diff) <= maxStep) this.effectiveSetpoint = t;
    else this.effectiveSetpoint += diff > 0 ? maxStep : -maxStep;
    return this.effectiveSetpoint;
  };
  PidController.prototype.update = function (setpoint, measurement, dt) {
    if (dt <= 0) return this.lastOutput;
    var d = Math.max(1e-6, Number(dt));
    var sp = this._rampSetpoint(setpoint, d);
    var meas = Number(measurement);
    var err = sp - meas;
    var p = this.gains.kp * err;
    this._integral = Math.max(-this.integralLimit, Math.min(this.integralLimit, this._integral + err * d));
    var i = this.gains.ki * this._integral;
    var rawD = this._prevMeasurement === null ? 0 : -(meas - this._prevMeasurement) / d;
    this._prevMeasurement = meas;
    this._filteredDerivative += this.derivativeAlpha * (rawD - this._filteredDerivative);
    var der = this.gains.kd * this._filteredDerivative;
    this.lastOutput = this.gains.clampOutput(p + i + der);
    return this.lastOutput;
  };
  root.PidController = PidController;
  if (typeof module !== "undefined" && module.exports) module.exports = PidController;
})(typeof globalThis !== "undefined" ? globalThis : this);
