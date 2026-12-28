// Swarm Game Script Library | 2D SDF Shape Math Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for sdf_primitives.js.

(function (root) {
  "use strict";
  function smoothUnion(d1, d2, k) {
    const kk = Math.max(0.0001, k);
    const h = Math.max(0, Math.min(1, 0.5 + 0.5 * (d2 - d1) / kk));
    return d2 * (1 - h) + d1 * h - kk * h * (1 - h);
  }
  root.SdfOps = { smoothUnion };
  if (typeof module !== "undefined" && module.exports) module.exports = { smoothUnion };

})(typeof globalThis !== "undefined" ? globalThis : window);
