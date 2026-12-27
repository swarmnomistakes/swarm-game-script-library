// Swarm Game Script Library | Behavior Tree Runner (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use behavior_tree_runner.js alongside ai_blackboard.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  const Status = { SUCCESS: 0, FAILURE: 1, RUNNING: 2 };
  function runSequence(steps, bb) {
    for (const s of steps) { const r = s(bb); if (r !== Status.SUCCESS) return r; }
    return Status.SUCCESS;
  }
  function runSelector(steps, bb) {
    for (const s of steps) { const r = s(bb); if (r !== Status.FAILURE) return r; }
    return Status.FAILURE;
  }
  function invert(r) {
    return r === Status.SUCCESS ? Status.FAILURE : r === Status.FAILURE ? Status.SUCCESS : Status.RUNNING;
  }
  root.SwarmBtRunner = { Status, runSequence, runSelector, invert };
  if (typeof module !== "undefined" && module.exports) module.exports = { Status, runSequence, runSelector, invert };
})(typeof globalThis !== "undefined" ? globalThis : this);
