// Swarm Game Script Library | Lap and Checkpoint Tracker (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include lap_tracker.js alongside arcade_vehicle.js or require it in Node.
//   2. Call tracker.tick(dt) and tracker.passCheckpoint(index).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmLapTracker = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmLapTracker {
    constructor(options) {
      const cfg = options || {};
      this.totalCheckpoints = Math.max(1, Number(cfg.totalCheckpoints || 4));
      this.totalLaps = Math.max(1, Number(cfg.totalLaps || 3));
      this.currentLap = 1; this.nextCheckpoint = 0;
      this.totalTime = 0; this.lapTime = 0; this.bestLap = Infinity; this.finished = false;
    }

    tick(dt) {
      if (this.finished) return;
      const d = Math.max(0, Number(dt || 0));
      this.totalTime += d; this.lapTime += d;
    }

    passCheckpoint(index) {
      if (this.finished || index !== this.nextCheckpoint) return false;
      this.nextCheckpoint += 1;
      if (this.nextCheckpoint >= this.totalCheckpoints) {
        this.nextCheckpoint = 0;
        if (this.lapTime < this.bestLap) this.bestLap = this.lapTime;
        this.lapTime = 0;
        if (this.currentLap >= this.totalLaps) this.finished = true;
        else this.currentLap += 1;
      }
      return true;
    }
  }

  return SwarmLapTracker;
}));
