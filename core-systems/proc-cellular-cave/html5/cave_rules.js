// Swarm Game Script Library | Cellular Automata Cave Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for cellular_cave.js.

(function (root) {
  "use strict";
  function smoothPass(grid, w, h) {
    return Array.from({ length: h }, (_, y) =>
      Array.from({ length: w }, (_, x) => {
        if (x === 0 || y === 0 || x === w - 1 || y === h - 1) return 1;
        let walls = 0;
        for (let dy = -1; dy <= 1; dy++) {
          for (let dx = -1; dx <= 1; dx++) {
            if (dx !== 0 || dy !== 0) walls += grid[y + dy][x + dx];
          }
        }
        return walls >= 5 ? 1 : walls <= 3 ? 0 : grid[y][x];
      })
    );
  }
  root.CaveRules = { smoothPass };
  if (typeof module !== "undefined" && module.exports) module.exports = { smoothPass };

})(typeof globalThis !== "undefined" ? globalThis : window);
