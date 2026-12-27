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
        while (came.has(k)) { const prev = came.get(k); path.unshift(prev); k = key(prev); }
        return path;
      }
      for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) {
        const n = { x: cur.x + dx, y: cur.y + dy };
        const nk = key(n);
        if (n.x < 0 || n.y < 0 || n.x >= w || n.y >= h || blockedSet.has(nk)) continue;
        const tent = (g.get(key(cur)) ?? 1e9) + 1;
        if (tent < (g.get(nk) ?? 1e9)) {
          came.set(nk, cur);
          g.set(nk, tent);
          if (!open.some((p) => p.x === n.x && p.y === n.y)) open.push(n);
        }
      }
    }
    return [];
  }
  root.SwarmGridAstar = { findPath };
  if (typeof module !== "undefined" && module.exports) module.exports = { findPath };
})(typeof globalThis !== "undefined" ? globalThis : this);
