// Swarm Game Script Library | Utility Curve Evaluator (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register actions with registerAction(name, considerations), then call selectBest(context) to rank decisions. Curve evaluation uses evaluate(x, kind, slope, exponent, midpoint); the exponential curve is (exp(k * v) - 1) / (exp(k) - 1), with k equal to the greater of 0.01 and slope * 4 and v clamped to [0, 1]. Unknown curve names throw RangeError.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var ResponseCurves = root.ResponseCurves || (typeof require === "function" ? require("./response_curves.js") : null) || (function () {
  var ResponseCurves = {
    clamp01: function (x) { return Math.max(0, Math.min(1, Number(x))); },
    evaluate: function (x, kind, slope, exponent, midpoint) {
      var v = ResponseCurves.clamp01(x);
      var kName = kind === undefined ? "linear" : kind;
      var s = slope === undefined ? 1 : slope;
      var m = midpoint === undefined ? 0.5 : midpoint;
      if (kName === "linear") return ResponseCurves.clamp01(v * s);
      if (kName === "quadratic") return ResponseCurves.clamp01(Math.pow(v, Math.max(0.1, exponent || 2)));
      if (kName === "exponential") {
        var k = Math.max(0.01, s * 4);
        return ResponseCurves.clamp01((Math.exp(k * v) - 1) / (Math.exp(k) - 1));
      }
      if (kName === "inverse") return 1 - v;
      if (kName === "logistic") return ResponseCurves.clamp01(1 / (1 + Math.exp(-(s * 10) * (v - m))));
      if (kName === "step") return v >= m ? 1 : 0;
      throw new RangeError("Unknown response curve kind: " + String(kName));
    },
    compensate: function (score, count) {
      if (count <= 1 || score <= 0) return score;
      var modFactor = 1 - 1 / count;
      return score + (1 - score) * modFactor * score;
    }
  };
    return ResponseCurves;
  })();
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
      var raw = Number((context && context[c.key]) || 0);
      var n = ResponseCurves.evaluate(raw, c.kind || "linear", c.slope, c.exponent, c.midpoint);
      prod *= n;
    }
    var mod = 1 - (1 / items.length);
    var makeUp = (1 - prod) * mod;
    return Math.max(0, Math.min(1, prod + makeUp * prod));
  };
  UtilityCurve.prototype.selectBest = function (context) {
    var bestName = null, bestScore = -1;
    var names = Object.keys(this.actions).sort();
    for (var i = 0; i < names.length; i += 1) {
      var sc = this.scoreAction(names[i], context);
      if (sc > bestScore) { bestScore = sc; bestName = names[i]; }
    }
    return { action: bestName, score: bestScore < 0 ? 0 : bestScore };
  };
  root.UtilityCurve = UtilityCurve;
  if (typeof module !== "undefined" && module.exports) module.exports = UtilityCurve;
})(typeof globalThis !== "undefined" ? globalThis : this);
