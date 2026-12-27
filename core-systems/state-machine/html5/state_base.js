// Swarm Game Script Library | Finite State Machine Base State (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include state_base.js before state_machine.js or require it in Node.
//   2. Subclass SwarmStateBase or pass plain objects with onEnter/onUpdate/onExit.

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmStateBase = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmStateBase {
    constructor(name) { this.name = String(name || "unnamed"); }
    onEnter(_ctx, _payload) {}
    onUpdate(_ctx, _dt) {}
    onExit(_ctx) {}
  }

  return SwarmStateBase;
}));
