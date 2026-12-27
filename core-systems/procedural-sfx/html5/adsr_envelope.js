// Swarm Game Script Library | Procedural SFX Envelope and Osc (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use adsr_envelope.js alongside oscillator_math.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  function evaluateAdsr(t, dur, a = 0.01, d = 0.08, s = 0.6, r = 0.1) {
    if (t < 0 || t > dur + r) return 0;
    if (t < a) return t / Math.max(0.0001, a);
    if (t < a + d) return 1 + (s - 1) * ((t - a) / Math.max(0.0001, d));
    if (t <= dur) return s;
    return s * (1 - (t - dur) / Math.max(0.0001, r));
  }
  root.SwarmAdsr = { evaluateAdsr };
  if (typeof module !== "undefined" && module.exports) module.exports = { evaluateAdsr };
})(typeof globalThis !== "undefined" ? globalThis : this);
