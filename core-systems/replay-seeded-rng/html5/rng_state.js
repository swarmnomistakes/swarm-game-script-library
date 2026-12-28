// Swarm Game Script Library | Deterministic Seeded PRNG Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for seeded_rng.js.

(function (root) {
  "use strict";
  function save(rng) { return rng.state >>> 0; }
  function restore(rng, saved) { rng.state = saved >>> 0; }
  root.RngState = { save, restore };
  if (typeof module !== "undefined" && module.exports) module.exports = { save, restore };

})(typeof globalThis !== "undefined" ? globalThis : window);
