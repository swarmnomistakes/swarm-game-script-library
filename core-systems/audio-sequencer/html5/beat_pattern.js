// Swarm Game Script Library | Audio Step Sequencer Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for step_sequencer.js.

(function (root) {
  "use strict";
  class BeatPattern {
    constructor(len = 16) {
      const n = Math.max(1, len);
      this.steps = new Array(n).fill(false);
      this.velocities = new Array(n).fill(0);
    }
    toggle(i, velocity = 1) {
      if (i >= 0 && i < this.steps.length) {
        if (this.steps[i]) {
          this.steps[i] = false;
          this.velocities[i] = 0;
        } else {
          this.setVelocity(i, velocity);
        }
      }
    }
    setVelocity(i, velocity) {
      if (i >= 0 && i < this.velocities.length) {
        const clamped = Math.max(0, Math.min(1, Number(velocity) || 0));
        this.velocities[i] = clamped;
        this.steps[i] = clamped > 0;
      }
    }
    getVelocity(i) {
      return i >= 0 && i < this.velocities.length ? this.velocities[i] : 0;
    }
    isActive(i) { return Boolean(this.steps[i]); }
  }
  root.SwarmBeatPattern = BeatPattern;
  if (typeof module !== "undefined" && module.exports) module.exports = { BeatPattern };
})(typeof globalThis !== "undefined" ? globalThis : this);
