// Swarm Game Script Library | BSP Dungeon Splitter (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use bsp_dungeon.js alongside corridor_carver.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function mulberry32(a) {
    return function () {
      let t = (a += 0x6d2b79f5);
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function generateRooms(width, height, minSize = 8, seed = 42) {
    if (width < 6 || height < 6 || minSize < 4) return [];
    const rng = mulberry32(seed);
    const leaves = [{ x: 1, y: 1, w: width - 2, h: height - 2 }];
    let i = 0;
    while (i < leaves.length) {
      const r = leaves[i];
      if (r.h > r.w && r.h >= minSize * 2) {
        const cut = minSize + Math.floor(rng() * (r.h - minSize * 2 + 1));
        leaves[i] = { x: r.x, y: r.y, w: r.w, h: cut };
        leaves.push({ x: r.x, y: r.y + cut, w: r.w, h: r.h - cut });
      } else if (r.w >= minSize * 2) {
        const cut = minSize + Math.floor(rng() * (r.w - minSize * 2 + 1));
        leaves[i] = { x: r.x, y: r.y, w: cut, h: r.h };
        leaves.push({ x: r.x + cut, y: r.y, w: r.w - cut, h: r.h });
      } else {
        i += 1;
      }
    }
    return leaves.map((leaf) => ({
      x: leaf.x + 1,
      y: leaf.y + 1,
      w: Math.max(2, leaf.w - 2),
      h: Math.max(2, leaf.h - 2)
    }));
  }
  root.BspDungeon = { generateRooms };
  if (typeof module !== "undefined" && module.exports) module.exports = { generateRooms };
})(typeof globalThis !== "undefined" ? globalThis : window);
