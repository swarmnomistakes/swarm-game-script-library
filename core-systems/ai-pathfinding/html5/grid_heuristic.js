// Swarm Game Script Library | Grid A* Pathfinding Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for grid_astar.js.

(function (root) {
  "use strict";
  function manhattan(a, b) { return Math.abs(a.x - b.x) + Math.abs(a.y - b.y); }
  function inBounds(p, w, h) { return p && p.x >= 0 && p.y >= 0 && p.x < w && p.y < h; }
  function isBlocked(p, w, h, blockedSet = new Set()) {
    if (!inBounds(p, w, h)) return true;
    return blockedSet.has(p.x + "," + p.y);
  }
  function isWalkable(p, w, h, blockedSet = new Set()) {
    return !isBlocked(p, w, h, blockedSet);
  }
  root.SwarmGridHeuristic = { manhattan, inBounds, isBlocked, isWalkable };
  if (typeof module !== "undefined" && module.exports) module.exports = { manhattan, inBounds, isBlocked, isWalkable };
})(typeof globalThis !== "undefined" ? globalThis : this);
