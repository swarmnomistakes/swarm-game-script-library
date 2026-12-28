// Swarm Game Script Library | Analog Deadzone Curve (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into process(rawX, rawY, dt).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var StickMath = root.StickMath || (typeof require === "function" ? require("./stick_math.js") : null) || (function () {
  var StickMath = {
    applyRadialDeadzone: function (x, y, inner, outer) {
      var inn = inner === undefined ? 0.15 : inner;
      var out = outer === undefined ? 0.95 : outer;
      var mag = Math.hypot(x, y);
      if (mag <= inn || mag <= 1e-9) return { x: 0, y: 0 };
      var norm = Math.min(1, (mag - inn) / Math.max(1e-6, out - inn));
      return { x: (x / mag) * norm, y: (y / mag) * norm };
    },
    applyAxialDeadzone: function (x, y, inner, outer) {
      var inn = inner === undefined ? 0.15 : inner;
      var out = outer === undefined ? 0.95 : outer;
      var span = Math.max(1e-6, out - inn);
      function axis(v) {
        var av = Math.abs(v);
        if (av <= inn || av <= 1e-9) return 0;
        var norm = Math.min(1, (av - inn) / span);
        return v < 0 ? -norm : norm;
      }
      return { x: axis(x), y: axis(y) };
    },
    applyExponent: function (x, y, exponent) {
      var mag = Math.hypot(x, y);
      if (mag <= 1e-9) return { x: 0, y: 0 };
      var curved = Math.pow(Math.min(1, mag), Math.max(0.1, exponent || 1.5));
      return { x: (x / mag) * curved, y: (y / mag) * curved };
    }
  };
    return StickMath;
  })();
  function DeadzoneCurve(inner, outer, exponent, digitalThreshold, smoothing, mode) {
    this.inner = Math.max(0, Math.min(0.9, inner === undefined ? 0.15 : inner));
    this.outer = Math.max(this.inner + 0.05, Math.min(1, outer === undefined ? 0.95 : outer));
    this.exponent = Math.max(0.1, exponent === undefined ? 1.5 : exponent);
    this.digitalThreshold = Math.max(0.1, Math.min(1, digitalThreshold === undefined ? 0.65 : digitalThreshold));
    this.smoothing = Math.max(0, smoothing === undefined ? 12 : smoothing);
    this.mode = mode === "axial" ? "axial" : "radial";
    this.x = 0;
    this.y = 0;
  }
  DeadzoneCurve.prototype.process = function (rawX, rawY, dt) {
    var d = dt === undefined ? 0.016 : dt;
    var cx, cy;
    if (this.mode === "axial") {
      var dz = StickMath.applyAxialDeadzone(rawX, rawY, this.inner, this.outer);
      cx = dz.x === 0 ? 0 : Math.sign(dz.x) * Math.pow(Math.abs(dz.x), this.exponent);
      cy = dz.y === 0 ? 0 : Math.sign(dz.y) * Math.pow(Math.abs(dz.y), this.exponent);
    } else {
      var rdz = StickMath.applyRadialDeadzone(rawX, rawY, this.inner, this.outer);
      var curved = StickMath.applyExponent(rdz.x, rdz.y, this.exponent);
      cx = curved.x; cy = curved.y;
    }
    if (this.smoothing > 0 && d > 0) {
      var alpha = Math.min(1, this.smoothing * d);
      this.x += (cx - this.x) * alpha;
      this.y += (cy - this.y) * alpha;
    } else {
      this.x = cx; this.y = cy;
    }
    var mag = Math.hypot(this.x, this.y);
    return {
      x: this.x, y: this.y,
      left: this.x <= -this.digitalThreshold,
      right: this.x >= this.digitalThreshold,
      up: this.y >= this.digitalThreshold,
      down: this.y <= -this.digitalThreshold,
      magnitude: mag, digital: mag >= this.digitalThreshold
    };
  };
  root.DeadzoneCurve = DeadzoneCurve;
  if (typeof module !== "undefined" && module.exports) module.exports = DeadzoneCurve;
})(typeof globalThis !== "undefined" ? globalThis : this);
