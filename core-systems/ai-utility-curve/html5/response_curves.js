// Swarm Game Script Library | Utility Curve Evaluator Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register actions with registerAction(name, considerations), then call selectBest(context) to rank decisions. Curve evaluation uses evaluate(x, kind, slope, exponent, midpoint); the exponential curve is (exp(k * v) - 1) / (exp(k) - 1), with k equal to the greater of 0.01 and slope * 4 and v clamped to [0, 1]. Unknown curve names throw RangeError.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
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
        if (k > 100) return ResponseCurves.clamp01(Math.exp(k * (v - 1)) * (1 - Math.exp(-k * v)) / (1 - Math.exp(-k)));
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
  root.ResponseCurves = ResponseCurves;
  if (typeof module !== "undefined" && module.exports) module.exports = ResponseCurves;
})(typeof globalThis !== "undefined" ? globalThis : this);
