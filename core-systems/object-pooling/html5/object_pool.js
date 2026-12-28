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
      this._pooledSet = new Set();
      for (let i = 0; i < prewarm; i++) {
        const obj = factory();
        this.available.push(obj);
        this._pooledSet.add(obj);
      }
    }
    acquire() {
      if (this.available.length > 0) {
        const obj = this.available.pop();
        this._pooledSet.delete(obj);
        return obj;
      }
      return this.factory();
    }
    release(item) {
      if (item === null || item === undefined || this._pooledSet.has(item)) return false;
      this._pooledSet.add(item);
      this.available.push(item);
      return true;
    }
  }
  root.SwarmObjectPool = ObjectPool;
  if (typeof module !== "undefined" && module.exports) module.exports = { ObjectPool };
})(typeof globalThis !== "undefined" ? globalThis : this);
