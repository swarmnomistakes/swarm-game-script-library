// Swarm Game Script Library | Survival Vitals and Day Cycle (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include survival_vitals.js in a script tag or require it in Node.
//   2. Call vitals.tick(dt) and vitals.consume({ food, water, heal }).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmSurvivalVitals = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmSurvivalVitals {
    constructor(options) {
      const cfg = options || {};
      this.maxHealth = Number(cfg.maxHealth || 100);
      this.health = this.maxHealth; this.hunger = 100; this.thirst = 100;
      this.hungerDrain = Number(cfg.hungerDrain || 0.8);
      this.thirstDrain = Number(cfg.thirstDrain || 1.2);
      this.starveDamage = Number(cfg.starveDamage || 2.5);
      this.dayLength = Math.max(1, Number(cfg.dayLength || 120));
      this.day = 1; this.timeOfDay = 0.25;
    }

    isNight() { return this.timeOfDay < 0.2 || this.timeOfDay >= 0.75; }

    tick(dt) {
      if (this.health <= 0) return;
      const d = Math.max(0, Number(dt || 0));
      this.hunger = Math.max(0, this.hunger - this.hungerDrain * d);
      this.thirst = Math.max(0, this.thirst - this.thirstDrain * d);
      if (this.hunger <= 0 || this.thirst <= 0) this.health = Math.max(0, this.health - this.starveDamage * d);
      this.timeOfDay += d / this.dayLength;
      while (this.timeOfDay >= 1) { this.timeOfDay -= 1; this.day += 1; }
    }

    consume(supply) {
      const s = supply || {};
      this.hunger = Math.min(100, Math.max(0, this.hunger + Number(s.food || 0)));
      this.thirst = Math.min(100, Math.max(0, this.thirst + Number(s.water || 0)));
      this.health = Math.min(this.maxHealth, Math.max(0, this.health + Number(s.heal || 0)));
    }
  }

  return SwarmSurvivalVitals;
}));
