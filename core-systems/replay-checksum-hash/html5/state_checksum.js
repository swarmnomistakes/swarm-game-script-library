// Swarm Game Script Library | Deterministic State Checksum (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use state_checksum.js alongside checksum_compare.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function fnv1a32(values) {
    let h = 2166136261 >>> 0;
    for (let i = 0; i < values.length; i++) {
      h ^= values[i] >>> 0;
      h = Math.imul(h, 16777619) >>> 0;
    }
    return h >>> 0;
  }
  root.StateChecksum = { fnv1a32 };
  if (typeof module !== "undefined" && module.exports) module.exports = { fnv1a32 };

})(typeof globalThis !== "undefined" ? globalThis : window);
