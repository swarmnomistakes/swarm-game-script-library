// Swarm Game Script Library | AI Vision Cone and Threat Memory (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use vision_cone.js alongside threat_memory.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function canSee(origin, forward, target, range = 220, halfAngleDeg = 45) {
    const dx = target.x - origin.x, dy = target.y - origin.y;
    const dist = Math.hypot(dx, dy);
    if (dist > range) return false;
    if (dist < 0.001) return true;
    const fl = Math.hypot(forward.x, forward.y) || 1;
    const dot = (forward.x / fl) * (dx / dist) + (forward.y / fl) * (dy / dist);
    return dot >= Math.cos((halfAngleDeg * Math.PI) / 180);
  }
  root.SwarmVisionCone = { canSee };
  if (typeof module !== "undefined" && module.exports) module.exports = { canSee };
})(typeof globalThis !== "undefined" ? globalThis : this);
