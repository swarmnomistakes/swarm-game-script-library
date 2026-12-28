// Swarm Game Script Library | GOAP Mini Planner Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with addAction(name, cost, preconditions, effects), then call plan(startState, goalState) to retrieve the lowest-cost plan or planWithStatus(startState, goalState) to also read the planning status.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var GoapWorldState = {
    matches: function (state, req) {
      var keys = Object.keys(req);
      for (var i = 0; i < keys.length; i += 1) {
        if (state[keys[i]] !== req[keys[i]]) return false;
      }
      return true;
    },
    applyEffects: function (state, effects) {
      var nxt = Object.assign({}, state, effects);
      return nxt;
    },
    mismatchCount: function (state, goal) {
      var keys = Object.keys(goal), c = 0;
      for (var i = 0; i < keys.length; i += 1) {
        if (state[keys[i]] !== goal[keys[i]]) c += 1;
      }
      return c;
    },
    key: function (state) {
      return Object.keys(state).sort().map(function (k) { return k + "=" + String(state[k]); }).join("|");
    }
  };
  root.GoapWorldState = GoapWorldState;
  if (typeof module !== "undefined" && module.exports) module.exports = GoapWorldState;
})(typeof globalThis !== "undefined" ? globalThis : this);
