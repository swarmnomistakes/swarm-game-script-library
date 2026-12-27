// Swarm Game Script Library | Directional Charge Detector (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  function ChargeDetector(requiredHold, releaseWindow, threshold) {
    this.requiredHold = Math.max(0.05, requiredHold === undefined ? 0.55 : requiredHold);
    this.releaseWindow = Math.max(0.02, releaseWindow === undefined ? 0.2 : releaseWindow);
    this.threshold = threshold === undefined ? 0.35 : threshold;
    this._holdDir = "neutral";
    this._holdTime = 0;
    this._ready = {};
  }
  ChargeDetector.prototype.update = function (x, y, dt) {
    var d = Math.max(0, dt || 0);
    var cur = (Math.abs(x) < this.threshold && Math.abs(y) < this.threshold)
      ? "neutral"
      : (Math.abs(x) >= Math.abs(y) ? (x > 0 ? "right" : "left") : (y > 0 ? "up" : "down"));
    if (cur === this._holdDir && cur !== "neutral") {
      this._holdTime += d;
    } else {
      if (this._holdTime >= this.requiredHold && this._holdDir !== "neutral") {
        this._ready[this._holdDir] = this.releaseWindow;
      }
      this._holdDir = cur;
      this._holdTime = cur !== "neutral" ? d : 0;
    }
    var keys = Object.keys(this._ready);
    for (var i = 0; i < keys.length; i += 1) {
      var k = keys[i];
      this._ready[k] -= d;
      if (this._ready[k] <= 0) delete this._ready[k];
    }
  };
  ChargeDetector.prototype.consumeChargeRelease = function (direction) {
    var k = String(direction);
    if (this._ready[k] !== undefined) { delete this._ready[k]; return true; }
    return false;
  };
  root.ChargeDetector = ChargeDetector;
  if (typeof module !== "undefined" && module.exports) module.exports = ChargeDetector;
})(typeof globalThis !== "undefined" ? globalThis : this);
