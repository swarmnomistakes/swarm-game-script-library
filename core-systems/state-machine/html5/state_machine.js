// Swarm Game Script Library | Modular Finite State Machine (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include state_machine.js in a script tag or require it in Node.
//   2. Register states with addState(name, handlers) and call transition(name).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmStateMachine = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmStateMachine {
    constructor(context) {
      this.context = context || {};
      this.states = new Map();
      this.currentName = "";
      this.currentState = null;
      this.history = [];
    }

    addState(name, stateObj) { this.states.set(String(name), stateObj || {}); return this; }

    transition(nextName, payload) {
      const key = String(nextName);
      if (!this.states.has(key)) return false;
      const prev = this.currentName;
      if (this.currentState && typeof this.currentState.onExit === "function") this.currentState.onExit(this.context);
      this.currentName = key;
      this.currentState = this.states.get(key);
      this.history.push({ from: prev, to: key });
      if (typeof this.currentState.onEnter === "function") this.currentState.onEnter(this.context, payload);
      return true;
    }

    update(dt) {
      if (this.currentState && typeof this.currentState.onUpdate === "function") {
        this.currentState.onUpdate(this.context, Number(dt || 0));
      }
    }
  }

  return SwarmStateMachine;
}));
