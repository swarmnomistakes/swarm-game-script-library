// Swarm Game Script Library | Audio Step Sequencer (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use step_sequencer.js alongside beat_pattern.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class StepSequencer {
    constructor(bpm = 120, totalSteps = 16) { this.bpm = bpm; this.totalSteps = totalSteps; this.step = 0; this.accum = 0; }
    stepDuration() { return 60 / Math.max(1, this.bpm) / 4; }
    tick(dt) {
      const fired = [];
      this.accum += dt;
      const dur = this.stepDuration();
      while (this.accum >= dur) { this.accum -= dur; fired.push(this.step); this.step = (this.step + 1) % this.totalSteps; }
      return fired;
    }
  }
  root.SwarmStepSequencer = StepSequencer;
  if (typeof module !== "undefined" && module.exports) module.exports = { StepSequencer };
})(typeof globalThis !== "undefined" ? globalThis : this);
