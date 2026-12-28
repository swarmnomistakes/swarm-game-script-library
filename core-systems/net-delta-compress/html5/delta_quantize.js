// Swarm Game Script Library | Delta State Compressor Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for delta_encoder.js.

(function (root) {
  "use strict";
  function packFloat(value, step = 0.01) {
    return Math.round(value / Math.max(0.0001, step));
  }
  function unpackFloat(packed, step = 0.01) {
    return packed * Math.max(0.0001, step);
  }
  root.DeltaQuantize = { packFloat, unpackFloat };
  if (typeof module !== "undefined" && module.exports) module.exports = { packFloat, unpackFloat };

})(typeof globalThis !== "undefined" ? globalThis : window);
