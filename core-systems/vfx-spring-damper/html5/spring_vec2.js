// Swarm Game Script Library | Critical Spring Damper Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for spring_damper.js.

(function (root) {
  "use strict";
  const SpringDamper = root.SpringDamper || (typeof require === "function" ? require("./spring_damper.js") : null);
  function stepSpringVec2(pos, target, vel, smoothTime, dt) {
    const sx = SpringDamper.stepSpring(pos.x, target.x, vel.x, smoothTime, dt);
    const sy = SpringDamper.stepSpring(pos.y, target.y, vel.y, smoothTime, dt);
    return { pos: { x: sx.value, y: sy.value }, vel: { x: sx.velocity, y: sy.velocity } };
  }
  function isSettled(ax, ay, bx, by, eps = 0.001, vx = 0, vy = 0, velEps = 0.01) {
    return Math.hypot(ax - bx, ay - by) <= eps && Math.hypot(vx, vy) <= velEps;
  }
  root.SpringVec2 = { stepSpringVec2, isSettled };
  if (typeof module !== "undefined" && module.exports) module.exports = { stepSpringVec2, isSettled };
})(typeof globalThis !== "undefined" ? globalThis : window);
