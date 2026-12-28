// Swarm Game Script Library | Network Snapshot Buffer (HTML5, JavaScript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use snapshot_buffer.js alongside snapshot_lerp.js in your html5 project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

(function (root) {
  "use strict";
  class SnapshotBuffer {
    constructor(capacity = 32) {
      this.capacity = Math.max(2, capacity);
      this.items = [];
    }
    push(time, x, y) {
      let inserted = false;
      for (let i = 0; i < this.items.length; i++) {
        if (this.items[i].t === time) {
          this.items[i] = { t: time, x, y };
          inserted = true;
          break;
        }
        if (time < this.items[i].t) {
          this.items.splice(i, 0, { t: time, x, y });
          inserted = true;
          break;
        }
      }
      if (!inserted) this.items.push({ t: time, x, y });
      while (this.items.length > this.capacity) this.items.shift();
    }
    sample(renderTime) {
      if (this.items.length === 0) return { x: 0, y: 0 };
      if (renderTime <= this.items[0].t) return { x: this.items[0].x, y: this.items[0].y };
      const last = this.items[this.items.length - 1];
      if (renderTime >= last.t) return { x: last.x, y: last.y };
      for (let i = 0; i < this.items.length - 1; i++) {
        const a = this.items[i], b = this.items[i + 1];
        if (renderTime >= a.t && renderTime <= b.t) {
          const span = b.t - a.t;
          if (span === 0) return { x: b.x, y: b.y };
          const alpha = (renderTime - a.t) / span;
          return { x: a.x + (b.x - a.x) * alpha, y: a.y + (b.y - a.y) * alpha };
        }
      }
      return { x: last.x, y: last.y };
    }
  }
  root.SnapshotBuffer = SnapshotBuffer;
  if (typeof module !== "undefined" && module.exports) module.exports = { SnapshotBuffer };
})(typeof globalThis !== "undefined" ? globalThis : window);
