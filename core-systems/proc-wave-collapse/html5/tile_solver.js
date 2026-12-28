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
  function hasContradiction(candidates) {
    return candidates.some((c) => c.length === 0);
  }
  function solveGrid(width, height, allTiles, adjacency, seed = 1) {
    if (!Number.isInteger(width) || !Number.isInteger(height) || width <= 0 || height <= 0 ||
        !Array.isArray(allTiles) || allTiles.length === 0 || !adjacency) {
      return { ok: false, grid: [], contradiction: 0 };
    }
    const rules = (tile) => Object.prototype.hasOwnProperty.call(adjacency, tile) ? (adjacency[tile] || []) : [];
    const mutual = Object.create(null);
    for (const tile of allTiles) mutual[tile] = Array.from(rules(tile)).filter((n) => Array.from(rules(n)).includes(tile));
    adjacency = mutual;
    let s = seed >>> 0;
    const nextInt = (n) => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s % n; };
    const cells = Array.from({ length: width * height }, () => allTiles.slice());
    const initQueue = Array.from({ length: cells.length }, (_, i) => i);
    while (initQueue.length > 0) {
      const cur = initQueue.shift();
      const cx = cur % width, cy = Math.floor(cur / width);
      const allowed = new Set();
      for (const t of cells[cur]) { for (const nb of (adjacency[t] || [])) allowed.add(nb); }
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const nx = cx + dx, ny = cy + dy;
        if (nx < 0 || ny < 0 || nx >= width || ny >= height) continue;
        const nidx = ny * width + nx;
        const filtered = cells[nidx].filter((opt) => allowed.has(opt));
        if (filtered.length === 0) return { ok: false, grid: [], contradiction: nidx };
        if (filtered.length < cells[nidx].length) { cells[nidx] = filtered; initQueue.push(nidx); }
      }
    }
    while (true) {
      if (hasContradiction(cells)) return { ok: false, grid: [], contradiction: cells.findIndex((c) => c.length === 0) };
      const idx = lowestEntropyIndex(cells);
      if (idx === -1) break;
      const opts = cells[idx];
      cells[idx] = [opts[nextInt(opts.length)]];
      const queue = [idx];
      while (queue.length > 0) {
        const cur = queue.shift();
        const cx = cur % width, cy = Math.floor(cur / width);
        const allowed = new Set();
        for (const t of cells[cur]) {
          for (const nb of (adjacency[t] || [])) allowed.add(nb);
        }
        for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
          const nx = cx + dx, ny = cy + dy;
          if (nx < 0 || ny < 0 || nx >= width || ny >= height) continue;
          const nidx = ny * width + nx;
          const filtered = cells[nidx].filter((opt) => allowed.has(opt));
          if (filtered.length === 0) return { ok: false, grid: [], contradiction: nidx };
          if (filtered.length < cells[nidx].length) {
            cells[nidx] = filtered;
            queue.push(nidx);
          }
        }
      }
    }
    return { ok: true, grid: cells.map((c) => c[0]) };
  }
  root.TileSolver = { lowestEntropyIndex, hasContradiction, solveGrid };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { lowestEntropyIndex, hasContradiction, solveGrid };
  }
})(typeof globalThis !== "undefined" ? globalThis : window);
