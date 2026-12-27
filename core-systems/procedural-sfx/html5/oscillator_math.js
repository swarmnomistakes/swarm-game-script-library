// Swarm Game Script Library | Procedural SFX Envelope and Osc Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for adsr_envelope.js.

(function (root) {
  "use strict";
  function sampleWave(kind, phase) {
    const p = ((phase % 1) + 1) % 1;
    if (kind === "square") return p < 0.5 ? 1 : -1;
    if (kind === "saw") return 2 * p - 1;
    if (kind === "triangle") return 4 * Math.abs(p - 0.5) - 1;
    return Math.sin(p * Math.PI * 2);
  }
  root.SwarmOscillator = { sampleWave };
  if (typeof module !== "undefined" && module.exports) module.exports = { sampleWave };
})(typeof globalThis !== "undefined" ? globalThis : this);
