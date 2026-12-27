// Swarm Game Script Library | Grid A* Pathfinding Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for grid_astar.js.

(function (root) {
  "use strict";
  function manhattan(a, b) { return Math.abs(a.x - b.x) + Math.abs(a.y - b.y); }
  root.SwarmGridHeuristic = { manhattan };
  if (typeof module !== "undefined" && module.exports) module.exports = { manhattan };
})(typeof globalThis !== "undefined" ? globalThis : this);
