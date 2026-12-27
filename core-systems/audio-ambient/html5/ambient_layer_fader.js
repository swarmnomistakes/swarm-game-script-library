// Swarm Game Script Library | Ambient Audio Crossfade Params (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use ambient_layer_fader.js alongside lfo_modulator.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class AmbientLayerFader {
    constructor() { this.weights = new Map(); }
    fadeToward(id, target, dt, rate = 0.5) {
      const cur = this.weights.get(id) || 0;
      const t = Math.max(0, Math.min(1, target));
      const diff = t - cur, step = rate * dt;
      const next = Math.abs(diff) <= step ? t : cur + Math.sign(diff) * step;
      this.weights.set(id, next);
      return next;
    }
  }
  root.SwarmAmbientFader = AmbientLayerFader;
  if (typeof module !== "undefined" && module.exports) module.exports = { AmbientLayerFader };
})(typeof globalThis !== "undefined" ? globalThis : this);
