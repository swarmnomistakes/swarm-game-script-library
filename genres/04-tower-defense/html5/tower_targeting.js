// Swarm Game Script Library | Tower Defense Targeting Engine (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include tower_targeting.js alongside wave_spawner.js or require it in Node.
//   2. Call tower.tick(dt, enemies) to acquire targets and apply damage.

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmTdTower = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmTdTower {
    constructor(options) {
      const cfg = options || {};
      this.x = Number(cfg.x || 0);
      this.y = Number(cfg.y || 0);
      this.range = Number(cfg.range || 160);
      this.damage = Number(cfg.damage || 20);
      this.fireInterval = Number(cfg.fireInterval || 0.75);
      this.mode = cfg.mode || "closest";
      this._cooldown = 0;
    }

    selectTarget(enemies) {
      let best = null;
      let bestMetric = this.mode === "closest" ? Infinity : -Infinity;
      for (let i = 0; i < enemies.length; i += 1) {
        const e = enemies[i];
        if (!e || e.hp <= 0) continue;
        const dist = Math.hypot(e.x - this.x, e.y - this.y);
        if (dist > this.range) continue;
        if (this.mode === "closest" && dist < bestMetric) { bestMetric = dist; best = e; }
        else if (this.mode === "strongest" && e.hp > bestMetric) { bestMetric = e.hp; best = e; }
      }
      return best;
    }

    tick(dt, enemies) {
      this._cooldown = Math.max(0, this._cooldown - Math.max(0, Number(dt || 0)));
      if (this._cooldown > 0) return null;
      const target = this.selectTarget(enemies || []);
      if (!target) return null;
      this._cooldown = this.fireInterval;
      target.hp = Math.max(0, target.hp - this.damage);
      return { target: target, damage: this.damage };
    }
  }

  return SwarmTdTower;
}));
