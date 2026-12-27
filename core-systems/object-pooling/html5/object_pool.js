// Swarm Game Script Library | Generic Object Pool (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use object_pool.js alongside pool_ttl_tracker.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class ObjectPool {
    constructor(factory, prewarm = 0) {
      this.factory = factory;
      this.available = [];
      for (let i = 0; i < prewarm; i++) this.available.push(factory());
    }
    acquire() { return this.available.length > 0 ? this.available.pop() : this.factory(); }
    release(item) { if (item !== null && item !== undefined) this.available.push(item); }
  }
  root.SwarmObjectPool = ObjectPool;
  if (typeof module !== "undefined" && module.exports) module.exports = { ObjectPool };
})(typeof globalThis !== "undefined" ? globalThis : this);
