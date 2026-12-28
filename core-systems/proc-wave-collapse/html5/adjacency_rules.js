// Swarm Game Script Library | Adjacency Tile Solver Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for tile_solver.js.

(function (root) {
  "use strict";
  function filterAllowed(cellOpts, neighborAllowed) {
    const allowed = new Set(neighborAllowed);
    return cellOpts.filter((item) => allowed.has(item));
  }
  root.AdjacencyRules = { filterAllowed };
  if (typeof module !== "undefined" && module.exports) module.exports = { filterAllowed };

})(typeof globalThis !== "undefined" ? globalThis : window);
