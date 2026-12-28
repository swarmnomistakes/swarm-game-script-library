// Swarm Game Script Library | Audio Mixer Bus and Ducking (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use mixer_ducking.js alongside db_converter.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class MixerDucking {
    constructor(speed = 6) { this.current = 1; this.target = 1; this.speed = speed; }
    setDucked(d, level = 0.35) { this.target = d ? level : 1; }
    processSidechain(inputLevel, threshold = 0.25, duckLevel = 0.35) {
      this.setDucked(inputLevel >= threshold, duckLevel);
    }
    tick(dt) {
      const diff = this.target - this.current;
      const step = this.speed * dt;
      this.current = Math.abs(diff) <= step ? this.target : this.current + Math.sign(diff) * step;
      return this.current;
    }
  }
  root.SwarmMixerDucking = MixerDucking;
  if (typeof module !== "undefined" && module.exports) module.exports = { MixerDucking };
})(typeof globalThis !== "undefined" ? globalThis : this);
