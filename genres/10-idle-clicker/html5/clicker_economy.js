// Swarm Game Script Library | Idle Clicker Economy (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include clicker_economy.js in a script tag or require it in Node.
//   2. Register generators with addGenerator() and call click(), buyGenerator(), and tick(dt).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmClickerEconomy = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmClickerEconomy {
    constructor(options) {
      const cfg = options || {};
      this.clickPower = Number(cfg.clickPower || 1);
      this.prestigeMultiplier = Number(cfg.prestigeMultiplier || 1);
      this.currency = 0; this.lifetimeEarned = 0; this.generators = new Map();
    }

    addGenerator(id, baseCost, rate, growth) {
      this.generators.set(String(id), {
        id: String(id), baseCost: Math.max(1, Number(baseCost || 10)),
        rate: Math.max(0, Number(rate || 1)), growth: Math.max(1.01, Number(growth || 1.15)), count: 0
      });
      return this;
    }

    getCost(id) { const g = this.generators.get(id); return g ? g.baseCost * Math.pow(g.growth, g.count) : Infinity; }
    incomePerSecond() {
      let total = 0;
      for (const g of this.generators.values()) total += g.rate * g.count;
      return total * this.prestigeMultiplier;
    }
    click() { const gain = this.clickPower * this.prestigeMultiplier; this.currency += gain; this.lifetimeEarned += gain; return gain; }
    buyGenerator(id) {
      const g = this.generators.get(id);
      const cost = this.getCost(id);
      if (!g || this.currency < cost) return false;
      this.currency -= cost; g.count += 1; return true;
    }
    tick(dt) { const gain = this.incomePerSecond() * Math.max(0, Number(dt || 0)); this.currency += gain; this.lifetimeEarned += gain; return gain; }
  }

  return SwarmClickerEconomy;
}));
