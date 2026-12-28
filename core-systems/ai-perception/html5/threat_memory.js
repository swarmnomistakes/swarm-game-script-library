// Swarm Game Script Library | AI Vision Cone and Threat Memory Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for vision_cone.js.

(function (root) {
  "use strict";
  class ThreatMemory {
    constructor() { this.scores = new Map(); }
    add(id, amt) { this.scores.set(id, (this.scores.get(id) || 0) + Math.max(0, amt)); }
    decay(dt, rate = 5) {
      for (const [k, v] of Array.from(this.scores.entries())) {
        const next = v - rate * dt;
        if (next <= 0) this.scores.delete(k);
        else this.scores.set(k, next);
      }
    }
    top() {
      let best = "", val = 0;
      for (const [k, v] of this.scores.entries()) if (v > val) { val = v; best = k; }
      return best;
    }
  }
  root.SwarmThreatMemory = ThreatMemory;
  if (typeof module !== "undefined" && module.exports) module.exports = { ThreatMemory };
})(typeof globalThis !== "undefined" ? globalThis : this);
