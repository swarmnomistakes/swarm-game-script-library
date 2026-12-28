// Swarm Game Script Library | Grid A* Pathfinding (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use grid_astar.js alongside grid_heuristic.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function findPath(start, goal, w, h, blockedSet = new Set()) {
    const key = (p) => p.x + "," + p.y;
    const inBounds = (p) => p && p.x >= 0 && p.y >= 0 && p.x < w && p.y < h;
    if (w <= 0 || h <= 0 || !inBounds(start) || !inBounds(goal)) return [];
    if (blockedSet.has(key(start)) || blockedSet.has(key(goal))) return [];
    const hDist = (a, b) => Math.abs(a.x - b.x) + Math.abs(a.y - b.y);
    const open = [start];
    const came = new Map();
    const g = new Map([[key(start), 0]]);
    while (open.length > 0) {
      let best = 0;
      let bestF = (g.get(key(open[0])) ?? 1e9) + hDist(open[0], goal);
      for (let i = 1; i < open.length; i++) {
        const f = (g.get(key(open[i])) ?? 1e9) + hDist(open[i], goal);
        if (f < bestF) { bestF = f; best = i; }
      }
      const cur = open.splice(best, 1)[0];
      if (cur.x === goal.x && cur.y === goal.y) {
        const path = [cur];
        let k = key(cur);
        while (came.has(k)) { const prev = came.get(k); path.push(prev); k = key(prev); }
        return path.reverse();
      }
      const dirs = [{ x: 1, y: 0 }, { x: -1, y: 0 }, { x: 0, y: 1 }, { x: 0, y: -1 }];
      for (const d of dirs) {
        const n = { x: cur.x + d.x, y: cur.y + d.y };
        if (!inBounds(n) || blockedSet.has(key(n))) continue;
        const nk = key(n);
        const ng = (g.get(key(cur)) ?? 1e9) + 1;
        if (ng < (g.get(nk) ?? 1e9)) {
          came.set(nk, cur);
          g.set(nk, ng);
          if (!open.some((o) => o.x === n.x && o.y === n.y)) open.push(n);
        }
      }
    }
    return [];
  }
  root.SwarmGridAstar = { findPath };
  if (typeof module !== "undefined" && module.exports) module.exports = { findPath };
})(typeof globalThis !== "undefined" ? globalThis : this);
