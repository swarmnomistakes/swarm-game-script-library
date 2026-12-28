// Swarm Game Script Library | Deterministic Seeded PRNG (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use seeded_rng.js alongside rng_state.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class SeededRng {
    constructor(seed = 1) { this.state = seed >>> 0; }
    nextU32() {
      this.state = (Math.imul(this.state, 1664525) + 1013904223) >>> 0;
      return this.state;
    }
    nextFloat() { return this.nextU32() / 4294967296; }
  }
  root.SeededRng = SeededRng;
  if (typeof module !== "undefined" && module.exports) module.exports = { SeededRng };

})(typeof globalThis !== "undefined" ? globalThis : window);
