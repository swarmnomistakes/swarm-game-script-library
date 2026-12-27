// Swarm Game Script Library | Delta State Compressor (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use delta_encoder.js alongside delta_quantize.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function encodeDelta(prev, next, eps = 0.001) {
    const diff = {};
    for (const key of Object.keys(next)) {
      const nv = next[key];
      if (!(key in prev)) diff[key] = nv;
      else if (typeof nv === "number" && typeof prev[key] === "number") {
        if (Math.abs(nv - prev[key]) > eps) diff[key] = nv;
      } else if (prev[key] !== nv) diff[key] = nv;
    }
    return diff;
  }
  function applyDelta(base, diff) {
    return Object.assign({}, base, diff);
  }
  root.DeltaEncoder = { encodeDelta, applyDelta };
})(typeof globalThis !== "undefined" ? globalThis : window);
