// Swarm Game Script Library | Status Effect Stacker (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use status_effect_tracker.js alongside effect_definition.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class StatusEffectTracker {
    constructor() { this.active = new Map(); }
    apply(id, duration, addStacks = 1, maxStacks = 5) {
      const cur = this.active.get(id);
      if (!cur) this.active.set(id, { time: duration, stacks: Math.min(addStacks, maxStacks) });
      else { cur.time = Math.max(cur.time, duration); cur.stacks = Math.min(maxStacks, cur.stacks + addStacks); }
    }
    tick(dt) {
      for (const [k, v] of this.active.entries()) { v.time -= dt; if (v.time <= 0) this.active.delete(k); }
    }
    getStacks(id) { const v = this.active.get(id); return v ? v.stacks : 0; }
  }
  root.SwarmStatusTracker = StatusEffectTracker;
  if (typeof module !== "undefined" && module.exports) module.exports = { StatusEffectTracker };
})(typeof globalThis !== "undefined" ? globalThis : this);
