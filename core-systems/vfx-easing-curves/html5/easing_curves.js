// Swarm Game Script Library | Easing Curve Library (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use easing_curves.js alongside bounce_curves.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function inOutCubic(t) {
    const x = Math.max(0, Math.min(1, t));
    return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  }
  function outBack(t) {
    const x = Math.max(0, Math.min(1, t));
    const c1 = 1.70158, c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  }
  function inOutQuint(t) {
    const x = Math.max(0, Math.min(1, t));
    return x < 0.5 ? 16 * Math.pow(x, 5) : 1 - Math.pow(-2 * x + 2, 5) / 2;
  }
  function outElastic(t) {
    const x = Math.max(0, Math.min(1, t));
    if (x === 0 || x === 1) return x;
    const c4 = (2 * Math.PI) / 3;
    return Math.pow(2, -10 * x) * Math.sin((x * 10 - 0.75) * c4) + 1;
  }
  root.EasingCurves = { inOutCubic, outBack, inOutQuint, outElastic };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { inOutCubic, outBack, inOutQuint, outElastic };
  }
})(typeof globalThis !== "undefined" ? globalThis : window);
