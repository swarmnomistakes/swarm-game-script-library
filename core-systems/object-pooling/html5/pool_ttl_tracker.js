// Swarm Game Script Library | Generic Object Pool Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for object_pool.js.

(function (root) {
  "use strict";
  class PoolTtlTracker {
    constructor() {
      this.ttls = new Map();
      this.refs = new Map();
    }
    track(id, sec, itemRef = null) {
      this.ttls.set(id, sec);
      if (itemRef !== null && itemRef !== undefined) this.refs.set(id, itemRef);
    }
    tick(dt, pool = null) {
      const expired = [];
      for (const [k, v] of Array.from(this.ttls.entries())) {
        if (v - dt <= 0) {
          expired.push(k);
          if (pool && typeof pool.release === "function" && this.refs.has(k)) {
            pool.release(this.refs.get(k));
          }
          this.ttls.delete(k);
          this.refs.delete(k);
        } else {
          this.ttls.set(k, v - dt);
        }
      }
      return expired;
    }
  }
  root.SwarmPoolTtl = PoolTtlTracker;
  if (typeof module !== "undefined" && module.exports) module.exports = { PoolTtlTracker };
})(typeof globalThis !== "undefined" ? globalThis : this);
