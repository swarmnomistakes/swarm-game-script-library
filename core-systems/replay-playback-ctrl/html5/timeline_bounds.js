// Swarm Game Script Library | Replay Playback Controller Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for playback_controller.js.

(function (root) {
  "use strict";
  function clampFrame(frame, total) {
    if (total <= 0) return 0;
    return Math.max(0, Math.min(total - 1, frame));
  }
  root.TimelineBounds = { clampFrame };
  if (typeof module !== "undefined" && module.exports) module.exports = { clampFrame };

})(typeof globalThis !== "undefined" ? globalThis : window);
