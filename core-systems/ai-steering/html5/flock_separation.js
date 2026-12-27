// Swarm Game Script Library | AI Steering Forces Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for steering_forces.js.

(function (root) {
  "use strict";
  function computeSeparation(pos, neighbors, minDist = 36) {
    let px = 0, py = 0, count = 0;
    for (const n of neighbors) {
      const dx = pos.x - n.x, dy = pos.y - n.y;
      const d = Math.hypot(dx, dy);
      if (d > 0.001 && d < minDist) { px += dx / (d * d); py += dy / (d * d); count += 1; }
    }
    return count > 0 ? { x: px / count, y: py / count } : { x: 0, y: 0 };
  }
  root.SwarmSeparation = { computeSeparation };
  if (typeof module !== "undefined" && module.exports) module.exports = { computeSeparation };
})(typeof globalThis !== "undefined" ? globalThis : this);
