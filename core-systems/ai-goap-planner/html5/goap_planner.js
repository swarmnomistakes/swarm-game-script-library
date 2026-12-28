// Swarm Game Script Library | GOAP Mini Planner (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with addAction(name, cost, preconditions, effects), then call plan(startState, goalState) to retrieve the lowest-cost plan or planWithStatus(startState, goalState) to also read the planning status.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function matches(state, req) {
    var keys = Object.keys(req || {});
    for (var i = 0; i < keys.length; i += 1) {
      if (state[keys[i]] !== req[keys[i]]) return false;
    }
    return true;
  }
  function keyOf(state) {
    return Object.keys(state).sort().map(function (k) { return k + "=" + String(state[k]); }).join("|");
  }
  function GoapPlanner(maxNodes) {
    this.actions = [];
    this.maxNodes = Math.max(1, maxNodes || 256);
    this.lastStatus = GoapPlanner.STATUS_NO_PLAN;
  }
  GoapPlanner.STATUS_OK = "ok";
  GoapPlanner.STATUS_ALREADY_SATISFIED = "already_satisfied";
  GoapPlanner.STATUS_NO_PLAN = "no_plan";
  GoapPlanner.STATUS_NODE_LIMIT = "node_limit";

  GoapPlanner.prototype.addAction = function (name, cost, preconditions, effects) {
    this.actions.push({
      name: String(name),
      cost: Math.max(0.01, Number(cost)),
      preconditions: Object.assign({}, preconditions),
      effects: Object.assign({}, effects)
    });
  };
  GoapPlanner.prototype.planWithStatus = function (startState, goalState) {
    if (matches(startState, goalState)) {
      this.lastStatus = GoapPlanner.STATUS_ALREADY_SATISFIED;
      return { status: GoapPlanner.STATUS_ALREADY_SATISFIED, plan: [], cost: 0 };
    }
    var open = [{ g: 0, order: 0, state: Object.assign({}, startState), path: [] }];
    var bestCost = {};
    bestCost[keyOf(startState)] = 0;
    var counter = 0;
    var expanded = 0;
    while (open.length > 0) {
      var bestIdx = 0;
      for (var i = 1; i < open.length; i += 1) {
        if (open[i].g < open[bestIdx].g || (open[i].g === open[bestIdx].g && open[i].order < open[bestIdx].order)) {
          bestIdx = i;
        }
      }
      var cur = open.splice(bestIdx, 1)[0];
      var skey = keyOf(cur.state);
      if (cur.g > bestCost[skey] + 1e-12) continue;
      if (matches(cur.state, goalState)) {
        this.lastStatus = GoapPlanner.STATUS_OK;
        return { status: GoapPlanner.STATUS_OK, plan: cur.path.slice(), cost: cur.g };
      }
      expanded += 1;
      if (expanded > this.maxNodes) {
        this.lastStatus = GoapPlanner.STATUS_NODE_LIMIT;
        return { status: GoapPlanner.STATUS_NODE_LIMIT, plan: [], cost: 0 };
      }
      for (var a = 0; a < this.actions.length; a += 1) {
        var act = this.actions[a];
        if (!matches(cur.state, act.preconditions)) continue;
        var nxt = Object.assign({}, cur.state, act.effects);
        var nkey = keyOf(nxt);
        var ng = cur.g + act.cost;
        if (bestCost[nkey] === undefined || ng + 1e-12 < bestCost[nkey]) {
          bestCost[nkey] = ng;
          counter += 1;
          open.push({ g: ng, order: counter, state: nxt, path: cur.path.concat([act.name]) });
        }
      }
    }
    this.lastStatus = GoapPlanner.STATUS_NO_PLAN;
    return { status: GoapPlanner.STATUS_NO_PLAN, plan: [], cost: 0 };
  };
  GoapPlanner.prototype.plan = function (startState, goalState) {
    return this.planWithStatus(startState, goalState).plan;
  };
  root.GoapPlanner = GoapPlanner;
  if (typeof module !== "undefined" && module.exports) module.exports = GoapPlanner;
})(typeof globalThis !== "undefined" ? globalThis : this);
