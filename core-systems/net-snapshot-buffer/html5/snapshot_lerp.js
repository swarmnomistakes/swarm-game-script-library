// Swarm Game Script Library | Network Snapshot Buffer Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for snapshot_buffer.js.

(function (root) {
  "use strict";
  function lerpScalar(a, b, t) {
    const c = Math.max(0, Math.min(1, t));
    return a + (b - a) * c;
  }
  function interpDelay(serverTickRate, multiplier = 2) {
    return multiplier / Math.max(1, serverTickRate);
  }
  root.SnapshotLerp = { lerpScalar, interpDelay };
  if (typeof module !== "undefined" && module.exports) module.exports = { lerpScalar, interpDelay };

})(typeof globalThis !== "undefined" ? globalThis : window);
