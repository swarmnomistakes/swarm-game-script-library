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
  function replayInputs(authoritativeState, pendingInputs, simulateStep) {
    let state = authoritativeState;
    for (const item of pendingInputs) {
      state = simulateStep(state, item.input, item.tick);
    }
    return state;
  }
  root.ReconcileHelper = { needsCorrection, replayInputs };
  if (typeof module !== "undefined" && module.exports) module.exports = { needsCorrection, replayInputs };
})(typeof globalThis !== "undefined" ? globalThis : window);
