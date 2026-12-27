// Swarm Game Script Library | GOAP Mini Planner (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function matches(state, req) {
    var keys = Object.keys(req);
    for (var i = 0; i < keys.length; i += 1) {
      if (state[keys[i]] !== req[keys[i]]) return false;
    }
    return true;
  }
  function mismatch(state, goal) {
    var keys = Object.keys(goal), c = 0;
    for (var i = 0; i < keys.length; i += 1) {
      if (state[keys[i]] !== goal[keys[i]]) c += 1;
    }
    return c;
  }
  function keyOf(state) {
    return Object.keys(state).sort().map(function (k) { return k + "=" + String(state[k]); }).join("|");
  }
  function GoapPlanner(maxNodes) {
    this.actions = [];
    this.maxNodes = Math.max(1, maxNodes || 256);
  }
  GoapPlanner.prototype.addAction = function (name, cost, preconditions, effects) {
    this.actions.push({ name: String(name), cost: Math.max(0.01, cost), preconditions: Object.assign({}, preconditions), effects: Object.assign({}, effects) });
  };
  GoapPlanner.prototype.plan = function (startState, goalState) {
    var open = [{ f: mismatch(startState, goalState), g: 0, state: Object.assign({}, startState), path: [] }];
    var best = {};
    best[keyOf(startState)] = 0;
    var visited = 0;
    while (open.length && visited < this.maxNodes) {
      open.sort(function (a, b) { return a.f - b.f; });
      var cur = open.shift();
      visited += 1;
      if (matches(cur.state, goalState)) return cur.path;
      for (var i = 0; i < this.actions.length; i += 1) {
        var act = this.actions[i];
        if (!matches(cur.state, act.preconditions)) continue;
        var nxt = Object.assign({}, cur.state, act.effects);
        var nk = keyOf(nxt);
        var ng = cur.g + act.cost;
        if (best[nk] === undefined || ng < best[nk]) {
          best[nk] = ng;
          open.push({ f: ng + mismatch(nxt, goalState), g: ng, state: nxt, path: cur.path.concat([act.name]) });
        }
      }
    }
    return [];
  };
  root.GoapPlanner = GoapPlanner;
  if (typeof module !== "undefined" && module.exports) module.exports = GoapPlanner;
})(typeof globalThis !== "undefined" ? globalThis : this);
