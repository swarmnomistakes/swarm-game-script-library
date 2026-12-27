// Swarm Game Script Library | Generic Object Pool Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for object_pool.js.

(function (root) {
  "use strict";
  class PoolTtlTracker {
    constructor() { this.ttls = new Map(); }
    track(id, sec) { this.ttls.set(id, sec); }
    tick(dt) {
      const expired = [];
      for (const [k, v] of this.ttls.entries()) {
        if (v - dt <= 0) { expired.push(k); this.ttls.delete(k); }
        else this.ttls.set(k, v - dt);
      }
      return expired;
    }
  }
  root.SwarmPoolTtl = PoolTtlTracker;
  if (typeof module !== "undefined" && module.exports) module.exports = { PoolTtlTracker };
})(typeof globalThis !== "undefined" ? globalThis : this);
