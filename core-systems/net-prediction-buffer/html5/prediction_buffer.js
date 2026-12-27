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
      for (const k of this.entries.keys()) {
        if (k < cutoff) this.entries.delete(k);
      }
    }
    pendingAfter(ackTick) {
      return Array.from(this.entries.entries())
        .filter(([t]) => t > ackTick)
        .sort((a, b) => a[0] - b[0])
        .map(([tick, v]) => ({ tick, input: v.input }));
    }
  }
  root.PredictionBuffer = PredictionBuffer;
})(typeof globalThis !== "undefined" ? globalThis : window);
