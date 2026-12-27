// Swarm Game Script Library | Utility Curve Evaluator (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register actions with named considerations and response curves, then call select_best(context) to rank decisions.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function UtilityCurve() { this.actions = {}; }
  UtilityCurve.prototype.registerAction = function (name, considerations) {
    this.actions[String(name)] = considerations.slice();
  };
  UtilityCurve.prototype.scoreAction = function (name, context) {
    var items = this.actions[name] || [];
    if (!items.length) return 0;
    var prod = 1;
    for (var i = 0; i < items.length; i += 1) {
      var c = items[i];
      var v = Math.max(0, Math.min(1, Number(context[c.key] || 0)));
      var n = v;
      if (c.kind === "quadratic") n = Math.pow(v, c.exponent || 2);
      else if (c.kind === "inverse") n = 1 - v;
      else if (c.kind === "step") n = v >= (c.midpoint === undefined ? 0.5 : c.midpoint) ? 1 : 0;
      prod *= Math.max(0, Math.min(1, n));
      if (prod <= 0) return 0;
    }
    if (items.length > 1) {
      var mod = 1 - 1 / items.length;
      prod = prod + (1 - prod) * mod * prod;
    }
    return prod;
  };
  UtilityCurve.prototype.selectBest = function (context) {
    var names = Object.keys(this.actions).sort();
    var bestName = null, bestScore = -1;
    for (var i = 0; i < names.length; i += 1) {
      var s = this.scoreAction(names[i], context);
      if (s > bestScore) { bestScore = s; bestName = names[i]; }
    }
    return { action: bestName, score: Math.max(0, bestScore) };
  };
  root.UtilityCurve = UtilityCurve;
  if (typeof module !== "undefined" && module.exports) module.exports = UtilityCurve;
})(typeof globalThis !== "undefined" ? globalThis : this);
