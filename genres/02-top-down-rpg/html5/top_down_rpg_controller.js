// Swarm Game Script Library | Top Down RPG Player Controller (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include top_down_rpg_controller.js in a script tag or require it in Node.
//   2. Call step(input, dt) and findInteractable(npcs).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmTopDownRpgController = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmTopDownRpgController {
    constructor(options) {
      const cfg = options || {};
      this.x = Number(cfg.x || 0); this.y = Number(cfg.y || 0);
      this.speed = Number(cfg.speed || 170); this.interactRange = Number(cfg.interactRange || 44);
      this.facing = { x: 0, y: 1 }; this.hp = Number(cfg.hp || 100); this.maxHp = this.hp; this.xp = 0; this.level = 1;
    }

    step(input, dt) {
      const inp = input || {};
      let dx = (inp.right ? 1 : 0) - (inp.left ? 1 : 0);
      let dy = (inp.down ? 1 : 0) - (inp.up ? 1 : 0);
      const len = Math.hypot(dx, dy);
      if (len > 0) { dx /= len; dy /= len; this.facing = { x: dx, y: dy }; }
      const d = Math.max(0, Number(dt || 0));
      this.x += dx * this.speed * d; this.y += dy * this.speed * d;
    }

    addXp(amount) {
      this.xp += Math.max(0, Math.floor(Number(amount || 0)));
      while (this.xp >= this.level * 100) { this.xp -= this.level * 100; this.level += 1; this.maxHp += 15; this.hp = this.maxHp; }
    }

    findInteractable(entities) {
      const px = this.x + this.facing.x * (this.interactRange * 0.5);
      const py = this.y + this.facing.y * (this.interactRange * 0.5);
      let best = null, bestDist = this.interactRange;
      const list = entities || [];
      for (let i = 0; i < list.length; i += 1) {
        const dist = Math.hypot(list[i].x - px, list[i].y - py);
        if (dist <= bestDist) { bestDist = dist; best = list[i]; }
      }
      return best;
    }
  }

  return SwarmTopDownRpgController;
}));
