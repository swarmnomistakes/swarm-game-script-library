// Swarm Game Script Library | Turn Based Grid Roguelike Baseline (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include grid_roguelike.js in a script tag or require it in Node.
//   2. Instantiate new SwarmGridRoguelike({ width: 20, height: 14, seed: 42 }) and call step(dx, dy).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmGridRoguelike = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  class SwarmGridRoguelike {
    constructor(options) {
      const cfg = options || {};
      this.width = Math.max(8, Number(cfg.width || 20));
      this.height = Math.max(8, Number(cfg.height || 14));
      this.rng = mulberry32(Number(cfg.seed || 1337));
      this.tiles = []; this.player = { x: 2, y: 2, hp: 20 }; this.enemies = []; this.turns = 0;
      this.generate();
    }

    generate() {
      this.tiles = Array.from({ length: this.height }, (_, y) =>
        Array.from({ length: this.width }, (_, x) => (x === 0 || y === 0 || x === this.width - 1 || y === this.height - 1) ? 1 : 0)
      );
      const walls = Math.floor(this.width * this.height * 0.12);
      for (let i = 0; i < walls; i += 1) {
        this.tiles[2 + Math.floor(this.rng() * (this.height - 4))][2 + Math.floor(this.rng() * (this.width - 4))] = 1;
      }
      this.player = { x: 2, y: 2, hp: 20 }; this.tiles[2][2] = 0;
      const ex = this.width - 3, ey = this.height - 3;
      this.tiles[ey][ex] = 0; this.enemies = [{ x: ex, y: ey, hp: 10 }]; this.turns = 0;
    }

    isWalkable(x, y) { return x >= 0 && y >= 0 && x < this.width && y < this.height && this.tiles[y][x] === 0; }

    step(dx, dy) {
      if (this.player.hp <= 0) return false;
      const tx = this.player.x + Math.sign(dx || 0), ty = this.player.y + Math.sign(dy || 0);
      const enemy = this.enemies.find(function (e) { return e.hp > 0 && e.x === tx && e.y === ty; });
      if (enemy) enemy.hp = Math.max(0, enemy.hp - 5);
      else if (this.isWalkable(tx, ty)) { this.player.x = tx; this.player.y = ty; }
      this._stepEnemies(); this.turns += 1; return true;
    }

    _stepEnemies() {
      for (let i = 0; i < this.enemies.length; i += 1) {
        const e = this.enemies[i];
        if (e.hp <= 0) continue;
        const dx = this.player.x - e.x, dy = this.player.y - e.y;
        const nx = Math.abs(dx) >= Math.abs(dy) ? e.x + Math.sign(dx) : e.x;
        const ny = Math.abs(dx) >= Math.abs(dy) ? e.y : e.y + Math.sign(dy);
        if (nx === this.player.x && ny === this.player.y) this.player.hp = Math.max(0, this.player.hp - 3);
        else if (this.isWalkable(nx, ny)) { e.x = nx; e.y = ny; }
      }
    }
  }

  return SwarmGridRoguelike;
}));
