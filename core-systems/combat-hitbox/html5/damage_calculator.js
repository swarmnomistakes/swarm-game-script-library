// Swarm Game Script Library | Combat Damage and I-Frames (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use damage_calculator.js alongside iframe_timer.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function computeDamage(raw, armor = 0, critMult = 1) {
    if (raw <= 0) return 0;
    const scaled = raw * Math.max(1, critMult);
    return Math.max(1, scaled * (100 / (100 + Math.max(0, armor))));
  }
  root.SwarmDamageCalculator = { computeDamage };
  if (typeof module !== "undefined" && module.exports) module.exports = { computeDamage };
})(typeof globalThis !== "undefined" ? globalThis : this);
