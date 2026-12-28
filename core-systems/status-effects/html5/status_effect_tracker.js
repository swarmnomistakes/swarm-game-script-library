// Swarm Game Script Library | Status Effect Stacker (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use status_effect_tracker.js alongside effect_definition.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class StatusEffectTracker {
    constructor() {
      this.active = new Map();
      this.definitions = new Map();
    }
    registerDefinition(def) {
      if (def && def.id) this.definitions.set(def.id, def);
    }
    apply(id, duration, addStacks = 1, maxStacks = 5, def = null, onTick = null) {
      if (def) this.definitions.set(id, def);
      const resolved = this.definitions.get(id) || null;
      const cap = resolved ? resolved.maxStacks : maxStacks;
      const tickInterval = resolved ? resolved.tickInterval : 0;
      const valuePerTick = resolved ? resolved.valuePerTick : 0;
      const cur = this.active.get(id);
      if (!cur) {
        this.active.set(id, {
          time: duration,
          stacks: Math.min(addStacks, cap),
          tickInterval,
          valuePerTick,
          tickAccum: 0,
          onTick: typeof onTick === "function" ? onTick : null
        });
      } else {
        cur.time = Math.max(cur.time, duration);
        cur.stacks = Math.min(cap, cur.stacks + addStacks);
        if (typeof onTick === "function") cur.onTick = onTick;
      }
    }
    tick(dt, onTick = null) {
      const events = [];
      for (const [k, v] of Array.from(this.active.entries())) {
        const effDt = Math.min(dt, Math.max(0, v.time));
        if (v.tickInterval > 0) {
          v.tickAccum += effDt;
          while (v.tickAccum >= v.tickInterval - 1e-9) {
            v.tickAccum -= v.tickInterval;
            const amount = v.valuePerTick * v.stacks;
            const ev = { effectId: k, amount, stacks: v.stacks };
            events.push(ev);
            if (typeof v.onTick === "function") v.onTick(ev);
            if (typeof onTick === "function") onTick(ev);
          }
        }
        v.time -= dt;
        if (v.time <= 0) this.active.delete(k);
      }
      return events;
    }
    getStacks(id) {
      const cur = this.active.get(id);
      return cur ? cur.stacks : 0;
    }
  }
  root.SwarmStatusEffectTracker = StatusEffectTracker;
  root.SwarmStatusTracker = StatusEffectTracker;
  if (typeof module !== "undefined" && module.exports) module.exports = { StatusEffectTracker };
})(typeof globalThis !== "undefined" ? globalThis : this);
