// Swarm Game Script Library | Directional Charge Detector (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consumeChargeRelease(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
  var DirectionQuantizer = root.DirectionQuantizer || (typeof require === "function" ? require("./direction_quantizer.js") : null) || (function () {
  var DirectionQuantizer = {
    toCardinal: function (x, y, threshold) {
      var th = threshold === undefined ? 0.35 : threshold;
      if (Math.abs(x) < th && Math.abs(y) < th) return "neutral";
      return Math.abs(x) >= Math.abs(y) ? (x > 0 ? "right" : "left") : (y > 0 ? "up" : "down");
    },
    toSector8: function (x, y, threshold) {
      var th = threshold === undefined ? 0.35 : threshold;
      if (Math.hypot(x, y) < th) return "neutral";
      var names = ["right", "up_right", "up", "up_left", "left", "down_left", "down", "down_right"];
      var idx = ((Math.round(Math.atan2(y, x) / (Math.PI / 4)) % 8) + 8) % 8;
      return names[idx];
    }
  };
    return DirectionQuantizer;
  })();
  function ChargeDetector(requiredHold, releaseWindow, threshold, neutralGrace) {
    this.requiredHold = Math.max(0.05, requiredHold === undefined ? 0.55 : requiredHold);
    this.releaseWindow = Math.max(0.02, releaseWindow === undefined ? 0.2 : releaseWindow);
    this.threshold = threshold === undefined ? 0.35 : threshold;
    this.neutralGrace = Math.max(0, neutralGrace === undefined ? 0.08 : neutralGrace);
    this._holdDir = "neutral";
    this._holdTime = 0;
    this._neutralElapsed = 0;
    this._ready = {};
  }
  ChargeDetector.prototype.update = function (x, y, dt) {
    var d = Math.max(0, dt || 0);
    Object.keys(this._ready).forEach(function (k) {
      this._ready[k] -= d;
      if (this._ready[k] <= 0) delete this._ready[k];
    }.bind(this));
    var cur = DirectionQuantizer.toSector8(x, y, this.threshold);
    if (cur === "neutral") {
      if (this._holdDir !== "neutral") {
        if (this._holdTime >= this.requiredHold) {
          this._ready[this._holdDir] = this.releaseWindow;
          this._holdDir = "neutral";
          this._holdTime = 0;
          this._neutralElapsed = 0;
        } else {
          this._neutralElapsed += d;
          if (this._neutralElapsed > this.neutralGrace) {
            this._holdDir = "neutral";
            this._holdTime = 0;
            this._neutralElapsed = 0;
          }
        }
      }
    } else if (cur === this._holdDir) {
      this._neutralElapsed = 0;
      this._holdTime += d;
    } else {
      if (this._holdDir !== "neutral" && this._holdTime >= this.requiredHold) {
        this._ready[this._holdDir] = this.releaseWindow;
      }
      this._holdDir = cur;
      this._holdTime = d;
      this._neutralElapsed = 0;
    }
    return cur;
  };
  ChargeDetector.prototype.consumeChargeRelease = function (direction) {
    if (this._ready[direction] > 0) { delete this._ready[direction]; return true; }
    return false;
  };
  root.ChargeDetector = ChargeDetector;
  if (typeof module !== "undefined" && module.exports) module.exports = ChargeDetector;
})(typeof globalThis !== "undefined" ? globalThis : this);
