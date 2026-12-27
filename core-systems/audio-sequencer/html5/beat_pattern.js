// Swarm Game Script Library | Audio Step Sequencer Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for step_sequencer.js.

(function (root) {
  "use strict";
  class BeatPattern {
    constructor(len = 16) { this.steps = new Array(len).fill(false); }
    toggle(i) { if (i >= 0 && i < this.steps.length) this.steps[i] = !this.steps[i]; }
    isActive(i) { return Boolean(this.steps[i]); }
  }
  root.SwarmBeatPattern = BeatPattern;
  if (typeof module !== "undefined" && module.exports) module.exports = { BeatPattern };
})(typeof globalThis !== "undefined" ? globalThis : this);
