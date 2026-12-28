// Swarm Game Script Library | Multi-Stop Color Ramp Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for color_ramp.js.

(function (root) {
  "use strict";
  function luminance(r, g, b) {
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  }
  root.ColorBlend = { luminance };
  if (typeof module !== "undefined" && module.exports) module.exports = { luminance };

})(typeof globalThis !== "undefined" ? globalThis : window);
