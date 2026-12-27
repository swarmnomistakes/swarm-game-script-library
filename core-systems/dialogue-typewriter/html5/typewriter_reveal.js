// Swarm Game Script Library | Dialogue Typewriter Reveal (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use typewriter_reveal.js alongside dialogue_history.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class TypewriterReveal {
    constructor(charsPerSec = 40) { this.text = ""; this.speed = charsPerSec; this.progress = 0; }
    start(text) { this.text = String(text || ""); this.progress = 0; }
    tick(dt) { this.progress = Math.min(this.text.length, this.progress + this.speed * dt); return this.text.slice(0, Math.floor(this.progress)); }
    isDone() { return Math.floor(this.progress) >= this.text.length; }
  }
  root.SwarmTypewriterReveal = TypewriterReveal;
  if (typeof module !== "undefined" && module.exports) module.exports = { TypewriterReveal };
})(typeof globalThis !== "undefined" ? globalThis : this);
