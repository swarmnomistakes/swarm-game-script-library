// Swarm Game Script Library | RTS Grid AStar Pathfinder (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include grid_astar.js alongside rts_selection.js or require it in Node.
//   2. Call pathfinder.findPath({ x: 0, y: 0 }, { x: 5, y: 5 }).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmGridAStar = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function keyOf(x, y) { return x + "," + y; }

  class SwarmGridAStar {
    constructor(width, height) {
      this.width = Math.max(1, Number(width || 16));
      this.height = Math.max(1, Number(height || 16));
      this.blocked = new Set();
    }

    inBounds(x, y) {
      return Number.isInteger(x) && Number.isInteger(y) && x >= 0 && y >= 0 && x < this.width && y < this.height;
    }

    setBlocked(x, y, flag) { if (flag) this.blocked.add(keyOf(x, y)); else this.blocked.delete(keyOf(x, y)); }

    findPath(start, goal) {
      if (!start || !goal) return [];
      if (!this.inBounds(start.x, start.y) || !this.inBounds(goal.x, goal.y)) return [];
      if (this.blocked.has(keyOf(start.x, start.y)) || this.blocked.has(keyOf(goal.x, goal.y))) return [];

      const open = [start];
      const closed = new Set();
      const cameFrom = new Map();
      const gScore = new Map([[keyOf(start.x, start.y), 0]]);
      const dirs = [[1,0],[-1,0],[0,1],[0,-1]];

      while (open.length > 0) {
        let bestIdx = 0, bestF = Infinity;
        for (let i = 0; i < open.length; i += 1) {
          const n = open[i];
          const f = gScore.get(keyOf(n.x, n.y)) + Math.abs(n.x - goal.x) + Math.abs(n.y - goal.y);
          if (f < bestF) { bestF = f; bestIdx = i; }
        }
        const cur = open.splice(bestIdx, 1)[0];
        const curK = keyOf(cur.x, cur.y);
        if (cur.x === goal.x && cur.y === goal.y) {
          const path = [cur];
          let k = curK;
          while (cameFrom.has(k)) { const p = cameFrom.get(k); path.push(p); k = keyOf(p.x, p.y); }
          return path.reverse();
        }
        closed.add(curK);
        for (let d = 0; d < dirs.length; d += 1) {
          const nx = cur.x + dirs[d][0], ny = cur.y + dirs[d][1], nk = keyOf(nx, ny);
          if (!this.inBounds(nx, ny)) continue;
          if (this.blocked.has(nk) || closed.has(nk)) continue;
          const tg = gScore.get(curK) + 1;
          if (!gScore.has(nk) || tg < gScore.get(nk)) {
            cameFrom.set(nk, cur); gScore.set(nk, tg);
            if (!open.some(function (o) { return o.x === nx && o.y === ny; })) open.push({ x: nx, y: ny });
          }
        }
      }
      return [];
    }
  }

  return SwarmGridAStar;
}));
