// Swarm Game Script Library | Behavior Tree Runner Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for behavior_tree_runner.js.

(function (root) {
  "use strict";
  class AiBlackboard {
    constructor() {
      this.data = new Map();
      this.schema = new Map();
    }
    declare(k, expectedType, defaultValue = undefined) {
      this.schema.set(k, expectedType);
      if (defaultValue !== undefined) this.set(k, defaultValue);
    }
    set(k, v) {
      if (this.schema.has(k)) {
        const expected = this.schema.get(k);
        const ok = typeof expected === "function" ? v instanceof expected : typeof v === expected;
        if (!ok) throw new TypeError(`AiBlackboard key "${k}" expects ${expected}, got ${typeof v}`);
      }
      this.data.set(k, v);
    }
    get(k, fb = null) { return this.data.has(k) ? this.data.get(k) : fb; }
    has(k) { return this.data.has(k); }
    remove(k) { this.data.delete(k); }
  }
  root.SwarmAiBlackboard = AiBlackboard;
  if (typeof module !== "undefined" && module.exports) module.exports = { AiBlackboard };
})(typeof globalThis !== "undefined" ? globalThis : this);
