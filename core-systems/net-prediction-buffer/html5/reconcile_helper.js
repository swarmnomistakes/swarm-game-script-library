// Swarm Game Script Library | Client Prediction Ring Buffer Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for prediction_buffer.js.

(function (root) {
  "use strict";
  function needsCorrection(ax, ay, bx, by, tol = 0.05) {
    return Math.hypot(ax - bx, ay - by) > tol;
  }
  root.ReconcileHelper = { needsCorrection };
})(typeof globalThis !== "undefined" ? globalThis : window);
