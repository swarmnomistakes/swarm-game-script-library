// Swarm Game Script Library | Branching Dialogue Graph (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use dialogue_runner.js alongside dialogue_conditions.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class DialogueRunner {
    constructor(nodes = {}, startId = "") { this.nodes = nodes; this.currentId = startId; }
    current() { return this.nodes[this.currentId] || null; }
    choices(flags = {}) {
      const n = this.current();
      if (!n || !Array.isArray(n.choices)) return [];
      return n.choices.filter((c) => {
        const req = c.require || {};
        return Object.keys(req).every((k) => flags[k] === req[k]);
      });
    }
    goTo(nextId) { if (!this.nodes[nextId]) return false; this.currentId = nextId; return true; }
  }
  root.SwarmDialogueRunner = DialogueRunner;
  if (typeof module !== "undefined" && module.exports) module.exports = { DialogueRunner };
})(typeof globalThis !== "undefined" ? globalThis : this);
