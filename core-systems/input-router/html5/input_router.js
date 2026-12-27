// Swarm Game Script Library | Unified Input Action Router (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include input_router.js in a script tag or require it in Node.
//   2. Call router.attach(window) in browsers, router.tick(dt) each frame, and router.getMoveVector().

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmInputRouter = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmInputRouter {
    constructor(options) {
      const cfg = options || {};
      this.bufferSeconds = Number(cfg.bufferSeconds || 0.14);
      this.bindings = Object.assign({
        left: ["ArrowLeft", "KeyA"], right: ["ArrowRight", "KeyD"],
        up: ["ArrowUp", "KeyW"], down: ["ArrowDown", "KeyS"],
        jump: ["Space"], action: ["KeyE", "Enter"]
      }, cfg.bindings || {});
      this.heldCodes = new Set();
      this.virtualHeld = new Set();
      this.buffers = new Map();
      this._onKeyDown = this._handleKeyDown.bind(this);
      this._onKeyUp = this._handleKeyUp.bind(this);
      this._target = null;
    }

    attach(target) {
      const t = target || (typeof window !== "undefined" ? window : null);
      if (!t || typeof t.addEventListener !== "function") return false;
      this._target = t;
      t.addEventListener("keydown", this._onKeyDown);
      t.addEventListener("keyup", this._onKeyUp);
      return true;
    }

    detach() {
      if (!this._target) return;
      this._target.removeEventListener("keydown", this._onKeyDown);
      this._target.removeEventListener("keyup", this._onKeyUp);
      this._target = null;
    }

    _handleKeyDown(ev) {
      const code = ev.code || ev.key;
      if (!this.heldCodes.has(code)) {
        this.heldCodes.add(code);
        for (const action of Object.keys(this.bindings)) {
          if (this.bindings[action].indexOf(code) >= 0) this.buffers.set(action, this.bufferSeconds);
        }
      }
    }

    _handleKeyUp(ev) { this.heldCodes.delete(ev.code || ev.key); }

    setVirtualAction(action, pressed) {
      if (pressed) {
        if (!this.virtualHeld.has(action)) this.buffers.set(action, this.bufferSeconds);
        this.virtualHeld.add(action);
      } else {
        this.virtualHeld.delete(action);
      }
    }

    isHeld(action) {
      if (this.virtualHeld.has(action)) return true;
      const codes = this.bindings[action] || [];
      for (let i = 0; i < codes.length; i += 1) if (this.heldCodes.has(codes[i])) return true;
      return false;
    }

    consumeBuffered(action) {
      if (this.buffers.has(action)) { this.buffers.delete(action); return true; }
      return false;
    }

    tick(dt) {
      const step = Math.max(0, Number(dt || 0));
      for (const [k, ttl] of this.buffers.entries()) {
        if (ttl - step <= 0) this.buffers.delete(k);
        else this.buffers.set(k, ttl - step);
      }
    }

    getMoveVector() {
      const x = (this.isHeld("right") ? 1 : 0) - (this.isHeld("left") ? 1 : 0);
      const y = (this.isHeld("down") ? 1 : 0) - (this.isHeld("up") ? 1 : 0);
      const len = Math.hypot(x, y);
      return len > 1 ? { x: x / len, y: y / len } : { x: x, y: y };
    }
  }

  return SwarmInputRouter;
}));
