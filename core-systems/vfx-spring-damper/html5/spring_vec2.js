// Swarm Game Script Library | Critical Spring Damper Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for spring_damper.js.

(function (root) {
  "use strict";
  function isSettled(ax, ay, bx, by, eps = 0.001) {
    return Math.hypot(ax - bx, ay - by) <= eps;
  }
  root.SpringVec2 = { isSettled };
})(typeof globalThis !== "undefined" ? globalThis : window);
