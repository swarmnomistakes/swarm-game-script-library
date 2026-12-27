// Swarm Game Script Library | Blackboard State Cache Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via set_value(key, value, ttl), call tick(dt) to expire stale keys, and poll drain_dirty() for changes.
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
