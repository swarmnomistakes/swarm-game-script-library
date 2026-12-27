// Swarm Game Script Library | 2D Platformer Player Controller (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include platformer_controller.js in a browser page or require it in Node.
//   2. Call controller.step({ left, right, jumpPressed, jumpHeld }, platforms, dt).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmPlatformerController = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmPlatformerController {
    constructor(options) {
      const cfg = options || {};
      this.x = Number(cfg.x || 0); this.y = Number(cfg.y || 0);
      this.w = Number(cfg.w || 28); this.h = Number(cfg.h || 40);
      this.vx = 0; this.vy = 0;
      this.moveSpeed = Number(cfg.moveSpeed || 260); this.accel = Number(cfg.accel || 1800);
      this.gravity = Number(cfg.gravity || 1100); this.jumpSpeed = Number(cfg.jumpSpeed || 460);
      this.coyoteTime = Number(cfg.coyoteTime || 0.12); this.bufferTime = Number(cfg.bufferTime || 0.12);
      this.onGround = false; this._coyote = 0; this._buffer = 0;
    }

    step(input, platforms, dt) {
      const d = Math.max(0, Number(dt || 0));
      const inp = input || {};
      const targetVx = ((inp.right ? 1 : 0) - (inp.left ? 1 : 0)) * this.moveSpeed;
      const dv = this.accel * d;
      if (Math.abs(targetVx - this.vx) <= dv) this.vx = targetVx;
      else this.vx += Math.sign(targetVx - this.vx) * dv;
      this._coyote = this.onGround ? this.coyoteTime : Math.max(0, this._coyote - d);
      this._buffer = inp.jumpPressed ? this.bufferTime : Math.max(0, this._buffer - d);
      if (this._buffer > 0 && this._coyote > 0) { this.vy = -this.jumpSpeed; this.onGround = false; this._buffer = 0; this._coyote = 0; }
      if (!inp.jumpHeld && this.vy < -120) this.vy *= 0.55;
      this.vy += this.gravity * d;
      this.x += this.vx * d;
      const prevBottom = this.y + this.h;
      this.y += this.vy * d;
      this.onGround = false;
      const list = platforms || [];
      for (let i = 0; i < list.length; i += 1) {
        const p = list[i];
        if (this.x + this.w > p.x && this.x < p.x + p.w && this.vy >= 0 && prevBottom <= p.y + 4 && this.y + this.h >= p.y) {
          this.y = p.y - this.h; this.vy = 0; this.onGround = true;
        }
      }
    }
  }

  return SwarmPlatformerController;
}));
