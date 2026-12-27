// Swarm Game Script Library | Offline Progress and Prestige Calculator (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include offline_prestige.js alongside clicker_economy.js or require it in Node.
//   2. Call computeOfflineGain(lastUnixSec, nowUnixSec, cps) and computePrestigePoints(lifetime).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmOfflinePrestige = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmOfflinePrestige {
    constructor(options) {
      const cfg = options || {};
      this.maxOfflineSec = Number(cfg.maxOfflineSec || 28800);
      this.efficiency = Math.max(0, Math.min(1, Number(cfg.efficiency !== undefined ? cfg.efficiency : 0.75)));
      this.threshold = Math.max(1, Number(cfg.threshold || 10000));
      this.bonusPerPoint = Number(cfg.bonusPerPoint || 0.1);
    }

    computeOfflineGain(lastUnixSec, nowUnixSec, incomePerSec) {
      const elapsed = Math.max(0, Math.min(this.maxOfflineSec, Number(nowUnixSec) - Number(lastUnixSec)));
      return elapsed * Math.max(0, Number(incomePerSec || 0)) * this.efficiency;
    }
    computePrestigePoints(lifetimeEarned) {
      const total = Number(lifetimeEarned || 0);
      return total < this.threshold ? 0 : Math.floor(Math.sqrt(total / this.threshold));
    }
    multiplierForPoints(points) { return 1 + Math.max(0, Math.floor(Number(points || 0))) * this.bonusPerPoint; }
  }

  return SwarmOfflinePrestige;
}));
