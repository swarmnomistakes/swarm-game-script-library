// Swarm Game Script Library | Cellular Automata Cave (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use cellular_cave.js alongside cave_rules.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function generateCave(w, h, fill = 0.45, steps = 4, seed = 13) {
    let s = seed >>> 0;
    const rnd = () => {
      s = (Math.imul(1664525, s) + 1013904223) >>> 0;
      return s / 4294967296;
    };
    let grid = Array.from({ length: h }, (_, y) =>
      Array.from({ length: w }, (_, x) =>
        x === 0 || y === 0 || x === w - 1 || y === h - 1 || rnd() < fill ? 1 : 0
      )
    );
    for (let i = 0; i < steps; i++) grid = root.CaveRules.smoothPass(grid, w, h);
    return grid;
  }
  root.CellularCave = { generateCave };
})(typeof globalThis !== "undefined" ? globalThis : window);
