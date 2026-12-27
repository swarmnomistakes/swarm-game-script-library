// Swarm Game Script Library | Dialogue Typewriter Reveal Helper (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for typewriter_reveal.js.

(function (root) {
  "use strict";
  class DialogueHistory {
    constructor(limit = 50) { this.limit = limit; this.entries = []; }
    record(speaker, text) { this.entries.push({ speaker, text }); if (this.entries.length > this.limit) this.entries.shift(); }
  }
  root.SwarmDialogueHistory = DialogueHistory;
  if (typeof module !== "undefined" && module.exports) module.exports = { DialogueHistory };
})(typeof globalThis !== "undefined" ? globalThis : this);
