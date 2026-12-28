// Swarm Game Script Library | Fixed Tick Network Clock Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for tick_clock.js.

(function (root) {
  "use strict";
  class TickSmoother {
    constructor() { this.offset = 0; }
    update(measuredError, gain = 0.1) {
      const g = Math.max(0, Math.min(1, gain));
      this.offset += (measuredError - this.offset) * g;
      return this.offset;
    }
  }
  root.TickSmoother = TickSmoother;
  if (typeof module !== "undefined" && module.exports) module.exports = { TickSmoother };

})(typeof globalThis !== "undefined" ? globalThis : window);
