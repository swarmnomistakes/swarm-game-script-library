// Swarm Game Script Library | Card Deck and Hand Manager (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include deck_manager.js in a script tag or require it in Node.
//   2. Instantiate new SwarmDeckManager(cards) and call draw(5), play(idx), discardHand().

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmDeckManager = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmDeckManager {
    constructor(cards, rng) {
      this.rng = typeof rng === "function" ? rng : Math.random;
      this.drawPile = (cards || []).map(function (c) { return Object.assign({}, c); });
      this.hand = [];
      this.discardPile = [];
      this.shuffle(this.drawPile);
    }

    shuffle(arr) {
      for (let i = arr.length - 1; i > 0; i -= 1) {
        const j = Math.floor(this.rng() * (i + 1));
        const tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
      }
    }

    draw(count) {
      const drawn = [];
      for (let i = 0; i < count; i += 1) {
        if (this.drawPile.length === 0) {
          if (this.discardPile.length === 0) break;
          this.drawPile = this.discardPile.splice(0);
          this.shuffle(this.drawPile);
        }
        const card = this.drawPile.pop();
        this.hand.push(card);
        drawn.push(card);
      }
      return drawn;
    }

    play(index) {
      if (index < 0 || index >= this.hand.length) return null;
      const card = this.hand.splice(index, 1)[0];
      this.discardPile.push(card);
      return card;
    }

    discardHand() { while (this.hand.length > 0) this.discardPile.push(this.hand.pop()); }
  }

  return SwarmDeckManager;
}));
