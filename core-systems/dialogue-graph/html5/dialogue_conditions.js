// Swarm Game Script Library | Branching Dialogue Graph Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for dialogue_runner.js.

(function (root) {
  "use strict";
  function matchesFlags(req = {}, flags = {}) {
    return Object.keys(req).every((k) => flags[k] === req[k]);
  }
  root.SwarmDialogueConditions = { matchesFlags };
  if (typeof module !== "undefined" && module.exports) module.exports = { matchesFlags };
})(typeof globalThis !== "undefined" ? globalThis : this);
