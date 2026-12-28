// Swarm Game Script Library | Seeded Heightmap Noise (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Browser: load value_hash.js BEFORE heightmap_noise.js.
// 2. Node/CommonJS: const { fbm } = require('./heightmap_noise.js'); (resolves ./value_hash.js automatically).

(function (root) {
  "use strict";
  const ValueHash = root.ValueHash || (typeof require === "function" ? require("./value_hash.js") : null);
  function fbm(x, y, octaves = 4, seed = 1) {
    let total = 0, amp = 0.5, freq = 1, norm = 0;
    for (let i = 0; i < octaves; i++) {
      total += ValueHash.sample2d(x * freq, y * freq, seed) * amp;
      norm += amp;
      amp *= 0.5;
      freq *= 2;
    }
    return total / Math.max(0.0001, norm);
  }
  root.HeightmapNoise = { fbm };
  if (typeof module !== "undefined" && module.exports) module.exports = { fbm };
})(typeof globalThis !== "undefined" ? globalThis : window);
