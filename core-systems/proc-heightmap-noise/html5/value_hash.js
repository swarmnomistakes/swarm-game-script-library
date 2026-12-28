// Swarm Game Script Library | Seeded Heightmap Noise Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for heightmap_noise.js.

(function (root) {
  "use strict";
  function lattice(ix, iy, seed) {
    let h = (Math.imul(ix | 0, 374761393) + Math.imul(iy | 0, 668265263) + Math.imul(seed | 0, 1442695041)) >>> 0;
    h = Math.imul((h ^ (h >>> 13)) >>> 0, 1274126177) >>> 0;
    return (h & 0x7fffffff) / 2147483647;
  }
  function sample2d(x, y, seed) {
    const ix = Math.floor(x), iy = Math.floor(y);
    const fx = x - ix, fy = y - iy;
    const u = fx * fx * (3 - 2 * fx);
    const v = fy * fy * (3 - 2 * fy);
    const a = lattice(ix, iy, seed) * (1 - u) + lattice(ix + 1, iy, seed) * u;
    const b = lattice(ix, iy + 1, seed) * (1 - u) + lattice(ix + 1, iy + 1, seed) * u;
    return a * (1 - v) + b * v;
  }
  root.ValueHash = { lattice, sample2d };
  if (typeof module !== "undefined" && module.exports) module.exports = { lattice, sample2d };
})(typeof globalThis !== "undefined" ? globalThis : window);
