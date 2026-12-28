// Swarm Game Script Library | Easing Curve Library Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for easing_curves.js.

(function (root) {
  "use strict";
  function outBounce(t) {
    let x = Math.max(0, Math.min(1, t));
    const n1 = 7.5625, d1 = 2.75;
    if (x < 1 / d1) return n1 * x * x;
    if (x < 2 / d1) return n1 * (x -= 1.5 / d1) * x + 0.75;
    if (x < 2.5 / d1) return n1 * (x -= 2.25 / d1) * x + 0.9375;
    return n1 * (x -= 2.625 / d1) * x + 0.984375;
  }
  root.BounceCurves = { outBounce };
  if (typeof module !== "undefined" && module.exports) module.exports = { outBounce };

})(typeof globalThis !== "undefined" ? globalThis : window);
