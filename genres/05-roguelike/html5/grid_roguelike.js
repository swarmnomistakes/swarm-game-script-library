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
      this.seed = Number(cfg.seed || 1337);
      this.rng = mulberry32(this.seed);
      this.tiles = []; this.rooms = []; this.player = { x: 2, y: 2, hp: 20 }; this.enemies = []; this.turns = 0;
      this.generate();
    }

    _carveRoom(rx, ry, rw, rh) {
      for (let y = ry; y < ry + rh; y += 1) {
        for (let x = rx; x < rx + rw; x += 1) {
          if (x > 0 && y > 0 && x < this.width - 1 && y < this.height - 1) this.tiles[y][x] = 0;
        }
      }
      return { cx: Math.floor(rx + rw / 2), cy: Math.floor(ry + rh / 2), x: rx, y: ry, w: rw, h: rh };
    }

    _carveCorridor(x1, y1, x2, y2) {
      let x = x1, y = y1;
      while (x !== x2) {
        this.tiles[y][x] = 0;
        x += x < x2 ? 1 : -1;
      }
      while (y !== y2) {
        this.tiles[y][x] = 0;
        y += y < y2 ? 1 : -1;
      }
      this.tiles[y2][x2] = 0;
    }

    generate() {
      // Fill with walls then carve connected seeded rooms + L-corridors
      this.tiles = Array.from({ length: this.height }, () => Array.from({ length: this.width }, () => 1));
      this.rooms = [];
      const roomCount = Math.max(3, Math.min(6, Math.floor((this.width * this.height) / 50)));
      for (let i = 0; i < roomCount; i += 1) {
        const rw = 3 + Math.floor(this.rng() * Math.min(4, Math.max(1, this.width - 6)));
        const rh = 3 + Math.floor(this.rng() * Math.min(3, Math.max(1, this.height - 6)));
        const rx = 1 + Math.floor(this.rng() * Math.max(1, this.width - rw - 2));
        const ry = 1 + Math.floor(this.rng() * Math.max(1, this.height - rh - 2));
        const room = this._carveRoom(rx, ry, rw, rh);
        if (this.rooms.length > 0) {
          const prev = this.rooms[this.rooms.length - 1];
          this._carveCorridor(prev.cx, prev.cy, room.cx, room.cy);
        }
        this.rooms.push(room);
      }
      const startRoom = this.rooms[0];
      const endRoom = this.rooms[this.rooms.length - 1];
      this.player = { x: startRoom.cx, y: startRoom.cy, hp: 20 };
      let ex = endRoom.cx, ey = endRoom.cy;
      if (ex === this.player.x && ey === this.player.y) {
        ex = Math.min(this.width - 2, ex + 1);
        this.tiles[ey][ex] = 0;
      }
      this.enemies = [{ x: ex, y: ey, hp: 10 }];
      this.turns = 0;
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
