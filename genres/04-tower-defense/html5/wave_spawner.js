// Swarm Game Script Library | Tower Defense Wave Spawner (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include wave_spawner.js in a script tag or require it in Node.
//   2. Call spawner.startNextWave() and spawner.tick(dt, onSpawnCallback).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmTdWaveSpawner = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmTdWaveSpawner {
    constructor(options) {
      const cfg = options || {};
      this.baseCount = Math.max(1, Number(cfg.baseCount || 5));
      this.growth = Math.max(1, Number(cfg.growth || 3));
      this.spawnInterval = Math.max(0.1, Number(cfg.spawnInterval || 0.8));
      this.wave = 0;
      this.pending = 0;
      this.timer = 0;
    }

    startNextWave() {
      this.wave += 1;
      this.pending = this.baseCount + (this.wave - 1) * this.growth;
      this.timer = 0;
      return { wave: this.wave, count: this.pending };
    }

    tick(dt, onSpawn) {
      if (this.pending <= 0) return 0;
      let spawned = 0;
      this.timer -= Math.max(0, Number(dt || 0));
      while (this.pending > 0 && this.timer <= 0) {
        this.pending -= 1;
        this.timer += this.spawnInterval;
        spawned += 1;
        if (typeof onSpawn === "function") onSpawn({ wave: this.wave, hp: 40 + this.wave * 15, speed: 60 + this.wave * 4 });
      }
      return spawned;
    }
  }

  return SwarmTdWaveSpawner;
}));
