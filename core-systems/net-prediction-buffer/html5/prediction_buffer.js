// Swarm Game Script Library | Client Prediction Ring Buffer (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use prediction_buffer.js alongside reconcile_helper.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class PredictionBuffer {
    constructor(maxHistory = 120) {
      this.maxHistory = Math.max(8, maxHistory);
      this.entries = new Map();
    }
    record(tick, input, state) {
      this.entries.set(tick, { input, state });
      const cutoff = tick - this.maxHistory;
      for (const k of Array.from(this.entries.keys())) {
        if (k < cutoff) this.entries.delete(k);
      }
    }
    pendingAfter(ackTick) {
      return Array.from(this.entries.entries())
        .filter(([t]) => t > ackTick)
        .sort((a, b) => a[0] - b[0])
        .map(([tick, entry]) => ({ tick, input: entry.input }));
    }
    reconcile(ackTick, authoritativeState, simulateStep) {
      for (const k of Array.from(this.entries.keys())) {
        if (k <= ackTick) this.entries.delete(k);
      }
      let state = authoritativeState;
      for (const item of this.pendingAfter(ackTick)) {
        state = simulateStep(state, item.input, item.tick);
        this.entries.set(item.tick, { input: item.input, state });
      }
      return state;
    }
  }
  root.PredictionBuffer = PredictionBuffer;
  if (typeof module !== "undefined" && module.exports) module.exports = { PredictionBuffer };
})(typeof globalThis !== "undefined" ? globalThis : window);
