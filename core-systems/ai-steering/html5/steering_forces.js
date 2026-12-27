// Swarm Game Script Library | AI Steering Forces (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use steering_forces.js alongside flock_separation.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function seek(pos, vel, target, maxSpeed) {
    const dx = target.x - pos.x, dy = target.y - pos.y;
    const len = Math.hypot(dx, dy) || 1;
    return { x: (dx / len) * maxSpeed - vel.x, y: (dy / len) * maxSpeed - vel.y };
  }
  function flee(pos, vel, threat, maxSpeed) {
    return seek(pos, vel, { x: pos.x * 2 - threat.x, y: pos.y * 2 - threat.y }, maxSpeed);
  }
  function arrive(pos, vel, target, maxSpeed, slowRadius = 80) {
    const dx = target.x - pos.x, dy = target.y - pos.y;
    const dist = Math.hypot(dx, dy);
    if (dist < 0.001) return { x: -vel.x, y: -vel.y };
    const speed = maxSpeed * Math.min(1, dist / Math.max(0.001, slowRadius));
    return { x: (dx / dist) * speed - vel.x, y: (dy / dist) * speed - vel.y };
  }
  root.SwarmSteering = { seek, flee, arrive };
  if (typeof module !== "undefined" && module.exports) module.exports = { seek, flee, arrive };
})(typeof globalThis !== "undefined" ? globalThis : this);
