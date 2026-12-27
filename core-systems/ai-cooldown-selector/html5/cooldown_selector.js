// Swarm Game Script Library | Cooldown Weighted Selector (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Add choices with weight and cooldown duration, tick(dt) each frame, and call pick() to choose an eligible action.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function CooldownSelector(seed, repeatPenalty) {
    this._state = ((seed === undefined ? 2026 : seed) >>> 0) || 1;
    this.repeatPenalty = Math.max(0, Math.min(1, repeatPenalty === undefined ? 0.5 : repeatPenalty));
    this.entries = [];
    this.lastPicked = null;
  }
  CooldownSelector.prototype.add = function (name, weight, cooldown) {
    this.entries.push({ name: String(name), weight: Math.max(0, weight || 1), cooldown: Math.max(0, cooldown || 0), timer: 0 });
  };
  CooldownSelector.prototype.tick = function (dt) {
    var d = Math.max(0, dt || 0);
    for (var i = 0; i < this.entries.length; i += 1) this.entries[i].timer = Math.max(0, this.entries[i].timer - d);
  };
  CooldownSelector.prototype.pick = function () {
    var total = 0, i, weights = [];
    for (i = 0; i < this.entries.length; i += 1) {
      var e = this.entries[i];
      var w = e.timer > 0 ? 0 : e.weight * (e.name === this.lastPicked ? this.repeatPenalty : 1);
      weights.push(w);
      total += w;
    }
    if (total <= 0) return null;
    this._state = (Math.imul(1664525, this._state) + 1013904223) >>> 0;
    var target = (this._state / 4294967296) * total, acc = 0;
    for (i = 0; i < weights.length; i += 1) {
      acc += weights[i];
      if (acc >= target) {
        this.entries[i].timer = this.entries[i].cooldown;
        this.lastPicked = this.entries[i].name;
        return this.entries[i].name;
      }
    }
    return null;
  };
  root.CooldownSelector = CooldownSelector;
  if (typeof module !== "undefined" && module.exports) module.exports = CooldownSelector;
})(typeof globalThis !== "undefined" ? globalThis : this);
