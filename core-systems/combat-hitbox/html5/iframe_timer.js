// Swarm Game Script Library | Combat Damage and I-Frames Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for damage_calculator.js.

(function (root) {
  "use strict";
  class IframeTimer {
    constructor() { this.remaining = 0; }
    trigger(sec = 0.5) { this.remaining = Math.max(this.remaining, sec); }
    tick(dt) { this.remaining = Math.max(0, this.remaining - dt); }
    isInvulnerable() { return this.remaining > 0; }
  }
  root.SwarmIframeTimer = IframeTimer;
  if (typeof module !== "undefined" && module.exports) module.exports = { IframeTimer };
})(typeof globalThis !== "undefined" ? globalThis : this);
