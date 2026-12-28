// Swarm Game Script Library | Multi-Stop Color Ramp (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use color_ramp.js alongside color_blend.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function sampleRamp(stops, t) {
    if (!stops.length) return [1, 1, 1];
    const x = Math.max(0, Math.min(1, t));
    if (x <= stops[0].pos) return stops[0].rgb;
    for (let i = 0; i < stops.length - 1; i++) {
      const a = stops[i], b = stops[i + 1];
      if (x >= a.pos && x <= b.pos) {
        const u = (x - a.pos) / Math.max(0.0001, b.pos - a.pos);
        return [
          a.rgb[0] + (b.rgb[0] - a.rgb[0]) * u,
          a.rgb[1] + (b.rgb[1] - a.rgb[1]) * u,
          a.rgb[2] + (b.rgb[2] - a.rgb[2]) * u,
        ];
      }
    }
    return stops[stops.length - 1].rgb;
  }
  root.ColorRamp = { sampleRamp };
  if (typeof module !== "undefined" && module.exports) module.exports = { sampleRamp };

})(typeof globalThis !== "undefined" ? globalThis : window);
