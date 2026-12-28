// Swarm Game Script Library | Cooldown Weighted Selector (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Add choices with add(name, weight, cooldown, predicate), change them with setWeight(name, weight) and setPredicate(name, predicate), call tick(dt) each frame, and call pick() to choose an eligible action.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function CooldownSelector(seed, repeatPenalty) {
    this._state = ((seed === undefined ? 2026 : seed) >>> 0) || 1;
    this.repeatPenalty = Math.max(0, Math.min(1, repeatPenalty === undefined ? 0.5 : repeatPenalty));
    this.entries = [];
    this.lastPicked = null;
  }
  CooldownSelector.prototype._nextUnit = function () {
    this._state = (Math.imul(1664525, this._state) + 1013904223) >>> 0;
    return this._state / 4294967296;
  };
  CooldownSelector.prototype.add = function (name, weight, cooldown, predicate) {
    this.entries.push({
      name: String(name),
      weight: Math.max(0, weight === undefined ? 1 : weight),
      cooldown: Math.max(0, cooldown || 0),
      timer: 0,
      predicate: typeof predicate === "function" ? predicate : null
    });
  };
  CooldownSelector.prototype.setWeight = function (name, weight) {
    for (var i = 0; i < this.entries.length; i += 1) {
      if (this.entries[i].name === String(name)) { this.entries[i].weight = Math.max(0, Number(weight)); return true; }
    }
    return false;
  };
  CooldownSelector.prototype.setPredicate = function (name, predicate) {
    for (var i = 0; i < this.entries.length; i += 1) {
      if (this.entries[i].name === String(name)) { this.entries[i].predicate = typeof predicate === "function" ? predicate : null; return true; }
    }
    return false;
  };
  CooldownSelector.prototype.tick = function (dt) {
    var d = Math.max(0, dt || 0);
    for (var i = 0; i < this.entries.length; i += 1) {
      if (this.entries[i].timer > 0) this.entries[i].timer = Math.max(0, this.entries[i].timer - d);
    }
  };
  CooldownSelector.prototype.pick = function () {
    var weights = [], total = 0, i;
    for (i = 0; i < this.entries.length; i += 1) {
      var e = this.entries[i];
      var ok = e.timer <= 0 && e.weight > 0 && (!e.predicate || Boolean(e.predicate()));
      var w = ok ? e.weight * (e.name === this.lastPicked ? this.repeatPenalty : 1) : 0;
      weights.push(w);
      total += w;
    }
    if (total <= 0) return null;
    var target = this._nextUnit() * total, acc = 0, idx = weights.length - 1;
    for (i = 0; i < weights.length; i += 1) {
      acc += weights[i];
      if (acc >= target && weights[i] > 0) { idx = i; break; }
    }
    var chosen = this.entries[idx];
    chosen.timer = chosen.cooldown;
    this.lastPicked = chosen.name;
    return chosen.name;
  };
  root.CooldownSelector = CooldownSelector;
  if (typeof module !== "undefined" && module.exports) module.exports = CooldownSelector;
})(typeof globalThis !== "undefined" ? globalThis : this);
