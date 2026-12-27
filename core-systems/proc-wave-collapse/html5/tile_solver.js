// Swarm Game Script Library | Adjacency Tile Solver (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use tile_solver.js alongside adjacency_rules.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function lowestEntropyIndex(candidates) {
    let bestIdx = -1;
    let bestCount = Infinity;
    for (let i = 0; i < candidates.length; i++) {
      const n = candidates[i].length;
      if (n > 1 && n < bestCount) { bestCount = n; bestIdx = i; }
    }
    return bestIdx;
  }
  root.TileSolver = { lowestEntropyIndex };
})(typeof globalThis !== "undefined" ? globalThis : window);
