// Swarm Game Script Library | Ambient Audio Crossfade Params Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for ambient_layer_fader.js.

(function (root) {
  "use strict";
  class LfoModulator {
    constructor(freqHz = 0.25) { this.freqHz = freqHz; this.phase = 0; }
    tick(dt, depth = 1) { this.phase = (this.phase + this.freqHz * dt) % 1; return Math.sin(this.phase * Math.PI * 2) * depth; }
  }
  root.SwarmLfoModulator = LfoModulator;
  if (typeof module !== "undefined" && module.exports) module.exports = { LfoModulator };
})(typeof globalThis !== "undefined" ? globalThis : this);
