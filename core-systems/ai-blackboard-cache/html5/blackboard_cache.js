// Swarm Game Script Library | Blackboard State Cache (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via set_value(key, value, ttl), call tick(dt) to expire stale keys, and poll drain_dirty() for changes.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function BlackboardCache() {
    this._entries = {};
    this._dirty = {};
  }
  BlackboardCache.prototype.setValue = function (key, value, ttl) {
    var k = String(key);
    var prev = this._entries[k];
    this._entries[k] = { value: value, ttl: (ttl === undefined || ttl === null) ? null : Math.max(0, Number(ttl)) };
    if (!prev || prev.value !== value) this._dirty[k] = true;
  };
  BlackboardCache.prototype.getValue = function (key, fallback) {
    var e = this._entries[String(key)];
    return e ? e.value : fallback;
  };
  BlackboardCache.prototype.tick = function (dt) {
    var expired = [], keys = Object.keys(this._entries);
    for (var i = 0; i < keys.length; i += 1) {
      var k = keys[i], e = this._entries[k];
      if (e.ttl !== null) {
        e.ttl -= Math.max(0, dt || 0);
        if (e.ttl <= 0) { delete this._entries[k]; this._dirty[k] = true; expired.push(k); }
      }
    }
    return expired;
  };
  BlackboardCache.prototype.drainDirty = function () {
    var out = Object.keys(this._dirty).sort();
    this._dirty = {};
    return out;
  };
  root.BlackboardCache = BlackboardCache;
  if (typeof module !== "undefined" && module.exports) module.exports = BlackboardCache;
})(typeof globalThis !== "undefined" ? globalThis : this);
