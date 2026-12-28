// Swarm Game Script Library | BSP Dungeon Splitter Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for bsp_dungeon.js.

(function (root) {
  "use strict";
  function lPath(ax, ay, bx, by) {
    const pts = [];
    const sx = bx >= ax ? 1 : -1;
    for (let x = ax; x !== bx; x += sx) pts.push([x, ay]);
    const sy = by >= ay ? 1 : -1;
    for (let y = ay; y !== by; y += sy) pts.push([bx, y]);
    pts.push([bx, by]);
    return pts;
  }
  root.CorridorCarver = { lPath };
  if (typeof module !== "undefined" && module.exports) module.exports = { lPath };

})(typeof globalThis !== "undefined" ? globalThis : window);
