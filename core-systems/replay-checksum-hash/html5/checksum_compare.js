// Swarm Game Script Library | Deterministic State Checksum Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for state_checksum.js.

(function (root) {
  "use strict";
  function matches(expected, actual) {
    return (expected >>> 0) === (actual >>> 0);
  }
  root.ChecksumCompare = { matches };
  if (typeof module !== "undefined" && module.exports) module.exports = { matches };

})(typeof globalThis !== "undefined" ? globalThis : window);
