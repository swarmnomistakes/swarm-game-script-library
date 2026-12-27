// Swarm Game Script Library | Analog Deadzone Curve (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function DeadzoneCurve(inner, outer, exponent, digitalThreshold, smoothing) {
    this.inner = Math.max(0, Math.min(0.9, inner === undefined ? 0.15 : inner));
    this.outer = Math.max(this.inner + 0.05, Math.min(1, outer === undefined ? 0.95 : outer));
    this.exponent = Math.max(0.1, exponent === undefined ? 1.5 : exponent);
    this.digitalThreshold = Math.max(0.1, Math.min(1, digitalThreshold === undefined ? 0.65 : digitalThreshold));
    this.smoothing = Math.max(0, smoothing === undefined ? 12 : smoothing);
    this.x = 0;
    this.y = 0;
  }
  DeadzoneCurve.prototype.process = function (rawX, rawY, dt) {
    var mag = Math.hypot(rawX, rawY);
    var cx = 0, cy = 0;
    if (mag > this.inner && mag > 1e-9) {
      var norm = Math.min(1, (mag - this.inner) / Math.max(1e-6, this.outer - this.inner));
      var curved = Math.pow(norm, this.exponent);
      cx = (rawX / mag) * curved;
      cy = (rawY / mag) * curved;
    }
    var d = dt === undefined ? 0.016 : dt;
    if (this.smoothing > 0 && d > 0) {
      var alpha = Math.min(1, this.smoothing * d);
      this.x += (cx - this.x) * alpha;
      this.y += (cy - this.y) * alpha;
    } else {
      this.x = cx;
      this.y = cy;
    }
    return {
      x: this.x,
      y: this.y,
      left: this.x <= -this.digitalThreshold,
      right: this.x >= this.digitalThreshold,
      up: this.y >= this.digitalThreshold,
      down: this.y <= -this.digitalThreshold
    };
  };
  root.DeadzoneCurve = DeadzoneCurve;
  if (typeof module !== "undefined" && module.exports) module.exports = DeadzoneCurve;
})(typeof globalThis !== "undefined" ? globalThis : this);
