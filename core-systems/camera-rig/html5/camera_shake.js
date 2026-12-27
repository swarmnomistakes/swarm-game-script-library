// Swarm Game Script Library | Camera Follow and Shake Rig Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for camera_follow.js.

(function (root) {
  "use strict";
  class CameraShake {
    constructor(maxOffset = 12, decay = 1.6) { this.trauma = 0; this.maxOffset = maxOffset; this.decay = decay; }
    addTrauma(a) { this.trauma = Math.min(1, Math.max(0, this.trauma + a)); }
    tick(dt, rng = Math.random) {
      this.trauma = Math.max(0, this.trauma - this.decay * dt);
      const p = this.trauma * this.trauma;
      return { x: (rng() * 2 - 1) * this.maxOffset * p, y: (rng() * 2 - 1) * this.maxOffset * p };
    }
  }
  root.SwarmCameraShake = CameraShake;
  if (typeof module !== "undefined" && module.exports) module.exports = { CameraShake };
})(typeof globalThis !== "undefined" ? globalThis : this);
