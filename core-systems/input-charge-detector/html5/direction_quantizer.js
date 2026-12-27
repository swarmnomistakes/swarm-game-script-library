// Swarm Game Script Library | Directional Charge Detector Helper (HTML5 Canvas, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
//   2. Zero external dependencies and zero network calls.

(function (root) {
  "use strict";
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
  root.DirectionQuantizer = DirectionQuantizer;
  if (typeof module !== "undefined" && module.exports) module.exports = DirectionQuantizer;
})(typeof globalThis !== "undefined" ? globalThis : this);
