// Swarm Game Script Library | Blackboard State Cache Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via setValue(key, value, ttl, scope), update counters via increment(key, amount, ttl, scope) and decrement(key, amount, ttl, scope), call tick(dt) to expire stale keys, and poll drainDirty() for changes. Use snapshotScopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function BlackboardEntry(value, ttl) {
    this.value = value;
    this.ttl = (ttl === undefined || ttl === null) ? null : Math.max(0, Number(ttl));
  }
  BlackboardEntry.prototype.tick = function (dt) {
    if (this.ttl === null) return false;
    this.ttl -= Math.max(0, dt || 0);
    return this.ttl <= 0;
  };
  root.BlackboardEntry = BlackboardEntry;
  if (typeof module !== "undefined" && module.exports) module.exports = BlackboardEntry;
})(typeof globalThis !== "undefined" ? globalThis : this);
