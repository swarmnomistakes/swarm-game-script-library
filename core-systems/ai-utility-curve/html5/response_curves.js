// Swarm Game Script Library | Utility Curve Evaluator Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register actions with named considerations and response curves, then call select_best(context) to rank decisions.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var ResponseCurves = {
    clamp01: function (x) { return Math.max(0, Math.min(1, Number(x))); },
    evaluate: function (x, kind, slope, exponent, midpoint) {
      var v = ResponseCurves.clamp01(x);
      var s = slope === undefined ? 1 : slope;
      var m = midpoint === undefined ? 0.5 : midpoint;
      if (kind === "quadratic") return ResponseCurves.clamp01(Math.pow(v, Math.max(0.1, exponent || 2)));
      if (kind === "inverse") return 1 - v;
      if (kind === "logistic") return ResponseCurves.clamp01(1 / (1 + Math.exp(-(s * 10) * (v - m))));
      if (kind === "step") return v >= m ? 1 : 0;
      return ResponseCurves.clamp01(v * s);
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
