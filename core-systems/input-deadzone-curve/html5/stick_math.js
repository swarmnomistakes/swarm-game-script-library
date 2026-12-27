// Swarm Game Script Library | Analog Deadzone Curve Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var StickMath = {
    applyRadialDeadzone: function (x, y, inner, outer) {
      var inn = inner === undefined ? 0.15 : inner;
      var out = outer === undefined ? 0.95 : outer;
      var mag = Math.hypot(x, y);
      if (mag <= inn || mag <= 1e-9) return { x: 0, y: 0 };
      var norm = Math.min(1, (mag - inn) / Math.max(1e-6, out - inn));
      return { x: (x / mag) * norm, y: (y / mag) * norm };
    },
    applyExponent: function (x, y, exponent) {
      var mag = Math.hypot(x, y);
      if (mag <= 1e-9) return { x: 0, y: 0 };
      var curved = Math.pow(Math.min(1, mag), Math.max(0.1, exponent || 1.5));
      return { x: (x / mag) * curved, y: (y / mag) * curved };
    }
  };
  root.StickMath = StickMath;
  if (typeof module !== "undefined" && module.exports) module.exports = StickMath;
})(typeof globalThis !== "undefined" ? globalThis : this);
