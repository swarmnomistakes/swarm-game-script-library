// Swarm Game Script Library | Seeded Heightmap Noise (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use heightmap_noise.js alongside value_hash.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function fbm(x, y, octaves = 4, seed = 1) {
    let total = 0, amp = 0.5, freq = 1, norm = 0;
    for (let i = 0; i < octaves; i++) {
      total += root.ValueHash.sample2d(x * freq, y * freq, seed) * amp;
      norm += amp;
      amp *= 0.5;
      freq *= 2;
    }
    return total / Math.max(0.0001, norm);
  }
  root.HeightmapNoise = { fbm };
})(typeof globalThis !== "undefined" ? globalThis : window);
