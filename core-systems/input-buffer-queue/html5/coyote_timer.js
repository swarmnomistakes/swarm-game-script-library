// Swarm Game Script Library | Coyote and Input Buffer Queue Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call push(action) on press, update(dt, grounded) each tick, and consume(action) when your state allows execution.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function CoyoteTimer(duration) {
    this.duration = Math.max(0, duration === undefined ? 0.12 : duration);
    this.remaining = 0;
  }
  CoyoteTimer.prototype.update = function (dt, isGrounded) {
    this.remaining = isGrounded ? this.duration : Math.max(0, this.remaining - Math.max(0, dt || 0));
  };
  CoyoteTimer.prototype.isActive = function () { return this.remaining > 0; };
  CoyoteTimer.prototype.consume = function () {
    if (this.remaining > 0) { this.remaining = 0; return true; }
    return false;
  };
  root.CoyoteTimer = CoyoteTimer;
  if (typeof module !== "undefined" && module.exports) module.exports = CoyoteTimer;
})(typeof globalThis !== "undefined" ? globalThis : this);
