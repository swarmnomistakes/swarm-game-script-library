// Swarm Game Script Library | Fixed Tick Network Clock (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use tick_clock.js alongside tick_smoother.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class TickClock {
    constructor(rateHz = 60) {
      this.tickRate = Math.max(1, rateHz);
      this.fixedDt = 1 / this.tickRate;
      this.accumulator = 0;
      this.tickIndex = 0;
    }
    advance(delta, maxSteps = 8) {
      this.accumulator += Math.max(0, delta);
      let steps = 0;
      while (this.accumulator >= this.fixedDt && steps < maxSteps) {
        this.accumulator -= this.fixedDt;
        this.tickIndex += 1;
        steps += 1;
      }
      return steps;
    }
  }
  root.TickClock = TickClock;
  if (typeof module !== "undefined" && module.exports) module.exports = { TickClock };

})(typeof globalThis !== "undefined" ? globalThis : window);
