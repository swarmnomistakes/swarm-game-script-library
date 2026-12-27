// Swarm Game Script Library | Critical Spring Damper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use spring_damper.js alongside spring_vec2.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function stepSpring(current, target, velocity, smoothTime, dt) {
    const st = Math.max(0.0001, smoothTime);
    const omega = 2 / st;
    const x = omega * dt;
    const exp = 1 / (1 + x + 0.48 * x * x + 0.235 * x * x * x);
    const change = current - target;
    const temp = (velocity + omega * change) * dt;
    return {
      value: target + (change + temp) * exp,
      velocity: (velocity - omega * temp) * exp,
    };
  }
  root.SpringDamper = { stepSpring };
})(typeof globalThis !== "undefined" ? globalThis : window);
