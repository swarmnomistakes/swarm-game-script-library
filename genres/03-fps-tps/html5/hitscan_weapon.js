// Swarm Game Script Library | Hitscan Weapon Module (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include hitscan_weapon.js alongside fps_raycaster.js or require it in Node.
//   2. Call weapon.tryFire(origin, dir, targets) to resolve closest target hit.

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmHitscanWeapon = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmHitscanWeapon {
    constructor(options) {
      const cfg = options || {};
      this.damage = Number(cfg.damage || 25);
      this.magSize = Math.max(1, Number(cfg.magSize || 12));
      this.ammo = this.magSize;
      this.fireCooldown = Number(cfg.fireCooldown || 0.2);
      this.reloadTime = Number(cfg.reloadTime || 1.2);
      this._cooldown = 0;
      this._reloading = 0;
    }

    tick(dt) {
      const d = Math.max(0, Number(dt || 0));
      if (this._cooldown > 0) this._cooldown = Math.max(0, this._cooldown - d);
      if (this._reloading > 0) {
        this._reloading = Math.max(0, this._reloading - d);
        if (this._reloading === 0) this.ammo = this.magSize;
      }
    }

    startReload() { if (this._reloading === 0 && this.ammo < this.magSize) this._reloading = this.reloadTime; }

    tryFire(origin, angle, targets) {
      if (this._cooldown > 0 || this._reloading > 0 || this.ammo <= 0) return null;
      this.ammo -= 1;
      this._cooldown = this.fireCooldown;
      const dx = Math.cos(angle);
      const dy = Math.sin(angle);
      let best = null;
      let bestDist = Infinity;
      const list = targets || [];
      for (let i = 0; i < list.length; i += 1) {
        const t = list[i];
        const vx = t.x - origin.x;
        const vy = t.y - origin.y;
        const proj = vx * dx + vy * dy;
        if (proj <= 0 || proj >= bestDist) continue;
        if (Math.abs(vx * dy - vy * dx) <= Number(t.radius || 0.4)) { bestDist = proj; best = t; }
      }
      if (best && typeof best.hp === "number") best.hp = Math.max(0, best.hp - this.damage);
      return { hit: best, distance: best ? bestDist : null };
    }
  }

  return SwarmHitscanWeapon;
}));
