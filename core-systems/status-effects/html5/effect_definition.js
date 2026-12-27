// Swarm Game Script Library | Status Effect Stacker Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for status_effect_tracker.js.

(function (root) {
  "use strict";
  function makeEffectDef(id, maxStacks = 5, tickInterval = 1, valuePerTick = 5) {
    return { id, maxStacks, tickInterval, valuePerTick };
  }
  root.SwarmEffectDef = { makeEffectDef };
  if (typeof module !== "undefined" && module.exports) module.exports = { makeEffectDef };
})(typeof globalThis !== "undefined" ? globalThis : this);
