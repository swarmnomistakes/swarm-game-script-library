// Swarm Game Script Library | Card Turn and Effect Resolver (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include card_turn_resolver.js alongside deck_manager.js or require it in Node.
//   2. Call startTurn(), playCard(card), and resolveEnemyHit(damage).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmCardTurnResolver = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmCardTurnResolver {
    constructor(options) {
      const cfg = options || {};
      this.maxEnergy = Math.max(1, Number(cfg.maxEnergy || 3));
      this.energy = this.maxEnergy;
      this.playerHp = Math.max(1, Number(cfg.playerHp || 60));
      this.enemyHp = Math.max(1, Number(cfg.enemyHp || 50));
      this.block = 0; this.turn = 0;
    }

    startTurn() { this.turn += 1; this.energy = this.maxEnergy; this.block = 0; }

    playCard(card) {
      const cost = Number(card && card.cost !== undefined ? card.cost : 1);
      if (cost > this.energy) return false;
      this.energy -= cost;
      this.enemyHp = Math.max(0, this.enemyHp - Number(card.damage || 0));
      this.block += Number(card.block || 0);
      return true;
    }

    resolveEnemyHit(rawDamage) {
      const dmg = Math.max(0, Number(rawDamage || 0));
      const absorbed = Math.min(this.block, dmg);
      this.block -= absorbed;
      const taken = dmg - absorbed;
      this.playerHp = Math.max(0, this.playerHp - taken);
      return taken;
    }
  }

  return SwarmCardTurnResolver;
}));
