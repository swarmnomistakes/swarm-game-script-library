// Swarm Game Script Library | Cooldown Weighted Selector Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Add choices with add(name, weight, cooldown, predicate), change them with setWeight(name, weight) and setPredicate(name, predicate), call tick(dt) each frame, and call pick() to choose an eligible action.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function WeightedPool(seed) {
    this._state = ((seed === undefined ? 2026 : seed) >>> 0) || 1;
  }
  WeightedPool.prototype.nextUnit = function () {
    this._state = (Math.imul(1664525, this._state) + 1013904223) >>> 0;
    return this._state / 4294967296;
  };
  WeightedPool.prototype.pickIndex = function (weights) {
    var total = 0, i;
    for (i = 0; i < weights.length; i += 1) total += Math.max(0, weights[i]);
    if (total <= 0) return -1;
    var target = this.nextUnit() * total, acc = 0;
    for (i = 0; i < weights.length; i += 1) {
      acc += Math.max(0, weights[i]);
      if (acc >= target) return i;
    }
    return weights.length - 1;
  };
  root.WeightedPool = WeightedPool;
  if (typeof module !== "undefined" && module.exports) module.exports = WeightedPool;
})(typeof globalThis !== "undefined" ? globalThis : this);
