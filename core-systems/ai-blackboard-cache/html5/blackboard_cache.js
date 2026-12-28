// Swarm Game Script Library | Blackboard State Cache (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via setValue(key, value, ttl, scope), update counters via increment(key, amount, ttl, scope) and decrement(key, amount, ttl, scope), call tick(dt) to expire stale keys, and poll drainDirty() for changes. Use snapshotScopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function BlackboardCache() {
    this._scopes = Object.create(null); this._scopes.global = Object.create(null);
    this._dirty = Object.create(null);
  }
  BlackboardCache.prototype._resolve = function (key, scope) {
    var s = scope ? String(scope) : "global";
    var k = String(key);
    return { scope: s, key: k, dirtyId: s === "global" ? k : s + ":" + k };
  };
  BlackboardCache.prototype.setValue = function (key, value, ttl, scope) {
    var r = this._resolve(key, scope);
    if (!this._scopes[r.scope]) this._scopes[r.scope] = Object.create(null);
    var prev = this._scopes[r.scope][r.key];
    this._scopes[r.scope][r.key] = { value: value, ttl: (ttl === undefined || ttl === null) ? null : Math.max(0, Number(ttl)) };
    if (!prev || prev.value !== value) this._dirty[r.dirtyId] = true;
  };
  BlackboardCache.prototype.getValue = function (key, fallback, scope) {
    var r = this._resolve(key, scope);
    var e = this._scopes[r.scope] && this._scopes[r.scope][r.key];
    return e ? e.value : fallback;
  };
  BlackboardCache.prototype.increment = function (key, amount, ttl, scope) {
    var r = this._resolve(key, scope);
    if (!this._scopes[r.scope]) this._scopes[r.scope] = Object.create(null);
    var entry = this._scopes[r.scope][r.key];
    var cur = 0;
    if (entry) {
      if (typeof entry.value !== "number" || !Number.isFinite(entry.value)) {
        throw new TypeError("Blackboard key is non-numeric: " + r.dirtyId);
      }
      cur = entry.value;
    }
    var delta = amount === undefined ? 1 : amount;
if (typeof delta !== "number" || !Number.isFinite(delta)) {
  throw new TypeError("Counter amount must be a finite number");
}
    var next = cur + delta;
    var resolvedTtl = (ttl !== undefined && ttl !== null) ? Math.max(0, Number(ttl)) : (entry ? entry.ttl : null);
    this._scopes[r.scope][r.key] = { value: next, ttl: resolvedTtl };
    this._dirty[r.dirtyId] = true;
    return next;
  };
  BlackboardCache.prototype.decrement = function (key, amount, ttl, scope) {
    return this.increment(key, -(amount === undefined ? 1 : Number(amount)), ttl, scope);
  };
  BlackboardCache.prototype.tick = function (dt) {
    var d = Math.max(0, dt || 0), expired = [];
    var scopes = Object.keys(this._scopes);
    for (var i = 0; i < scopes.length; i += 1) {
      var s = scopes[i], bucket = this._scopes[s];
      var keys = Object.keys(bucket);
      for (var j = 0; j < keys.length; j += 1) {
        var k = keys[j], e = bucket[k];
        if (e.ttl !== null) {
          e.ttl -= d;
          if (e.ttl <= 0) {
            delete bucket[k];
            var did = s === "global" ? k : s + ":" + k;
            this._dirty[did] = true;
            expired.push(did);
          }
        }
      }
    }
    return expired;
  };
  BlackboardCache.prototype.drainDirty = function () {
    var out = Object.keys(this._dirty).sort();
    this._dirty = Object.create(null);
    return out;
  };
  function defineValue(obj, key, value) {
    Object.defineProperty(obj, key, { value: value, enumerable: true, writable: true, configurable: true });
  }
  BlackboardCache.prototype.snapshotScopes = function () {
    var result = {};
    Object.keys(this._scopes).forEach(function (s) {
      if (s !== "global" && Object.keys(this._scopes[s]).length > 0) {
        var sub = {};
        Object.keys(this._scopes[s]).forEach(function (k) { defineValue(sub, k, this._scopes[s][k].value); }.bind(this));
        defineValue(result, s, sub);
      }
    }.bind(this));
    return result;
  };
  BlackboardCache.prototype.snapshot = function (scope) {
    var out = {};
    if (scope) {
      var b = this._scopes[String(scope)] || {};
      Object.keys(b).forEach(function (k) { defineValue(out, k, b[k].value); });
      return out;
    }
    Object.keys(this._scopes.global).forEach(function (k) { defineValue(out, k, this._scopes.global[k].value); }.bind(this));
    var scopes = this.snapshotScopes();
    Object.keys(scopes).forEach(function (s) {
      if (!Object.prototype.hasOwnProperty.call(out, s)) defineValue(out, s, scopes[s]);
    });
    return out;
  };
  root.BlackboardCache = BlackboardCache;
  if (typeof module !== "undefined" && module.exports) module.exports = BlackboardCache;
})(typeof globalThis !== "undefined" ? globalThis : this);
