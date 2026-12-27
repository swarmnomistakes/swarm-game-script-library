// Swarm Game Script Library | Arcade Vehicle Physics (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include arcade_vehicle.js in a script tag or require it in Node.
//   2. Call vehicle.step({ throttle, steer }, dt) each frame.

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmArcadeVehicle = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmArcadeVehicle {
    constructor(options) {
      const cfg = options || {};
      this.x = Number(cfg.x || 0); this.y = Number(cfg.y || 0); this.angle = Number(cfg.angle || 0);
      this.vx = 0; this.vy = 0; this.speed = 0;
      this.maxSpeed = Number(cfg.maxSpeed || 420); this.accel = Number(cfg.accel || 360);
      this.brake = Number(cfg.brake || 520); this.drag = Number(cfg.drag || 140);
      this.turnRate = Number(cfg.turnRate || 3.1); this.grip = Number(cfg.grip || 6.0);
    }

    step(input, dt) {
      const d = Math.max(0, Number(dt || 0));
      const inp = input || {};
      const throttle = Number(inp.throttle || 0);
      const steer = Number(inp.steer || 0);
      if (throttle > 0) this.speed = Math.min(this.maxSpeed, this.speed + throttle * this.accel * d);
      else if (throttle < 0) this.speed = Math.max(-this.maxSpeed * 0.4, this.speed + throttle * this.brake * d);
      else if (Math.abs(this.speed) <= this.drag * d) this.speed = 0;
      else this.speed -= Math.sign(this.speed) * this.drag * d;
      const factor = Math.min(1, Math.abs(this.speed) / Math.max(1, this.maxSpeed * 0.35));
      this.angle += steer * this.turnRate * factor * (this.speed >= 0 ? 1 : -1) * d;
      const blend = Math.min(1, this.grip * d);
      this.vx += (Math.cos(this.angle) * this.speed - this.vx) * blend;
      this.vy += (Math.sin(this.angle) * this.speed - this.vy) * blend;
      this.x += this.vx * d; this.y += this.vy * d;
    }
  }

  return SwarmArcadeVehicle;
}));
