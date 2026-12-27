// Swarm Game Script Library | Camera Follow and Shake Rig (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use camera_follow.js alongside camera_shake.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function stepCamera(cur, target, dt, smooth = 8) {
    const t = 1 - Math.exp(-Math.max(0.01, smooth) * dt);
    return { x: cur.x + (target.x - cur.x) * t, y: cur.y + (target.y - cur.y) * t };
  }
  root.SwarmCameraFollow = { stepCamera };
  if (typeof module !== "undefined" && module.exports) module.exports = { stepCamera };
})(typeof globalThis !== "undefined" ? globalThis : this);
