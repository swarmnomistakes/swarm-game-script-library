// Swarm Game Script Library | 2D SDF Shape Math (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use sdf_primitives.js alongside sdf_ops.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function sdCircle(px, py, r) {
    return Math.hypot(px, py) - r;
  }
  function sdBox(px, py, bx, by) {
    const dx = Math.abs(px) - bx;
    const dy = Math.abs(py) - by;
    return Math.hypot(Math.max(dx, 0), Math.max(dy, 0)) + Math.min(Math.max(dx, dy), 0);
  }
  function sdfRoundedBox(px, py, bx, by, radius = 0) {
    const r = Math.max(0, radius);
    return sdBox(px, py, bx - r, by - r) - r;
  }
  root.SdfPrimitives = { sdCircle, sdBox, sdfRoundedBox };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { sdCircle, sdBox, sdfRoundedBox };
  }
})(typeof globalThis !== "undefined" ? globalThis : window);
