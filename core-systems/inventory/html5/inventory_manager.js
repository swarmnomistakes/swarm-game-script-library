// Swarm Game Script Library | Stackable Inventory Manager (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include inventory_manager.js in a script tag or require it in Node.
//   2. Instantiate new SwarmInventoryManager({ slotCount: 20 }) and call addItem / removeItem.

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmInventoryManager = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmInventoryManager {
    constructor(options) {
      const cfg = options || {};
      this.slotCount = Math.max(1, Number(cfg.slotCount || 20));
      this.registry = cfg.registry || null;
      this.slots = Array.from({ length: this.slotCount }, function () {
        return { itemId: "", qty: 0, maxStack: 99 };
      });
      this.listeners = [];
    }

    onChange(fn) { if (typeof fn === "function") this.listeners.push(fn); }
    _emit() { for (let i = 0; i < this.listeners.length; i += 1) this.listeners[i](this.slots); }

    _resolveMaxStack(itemId, fallbackMax) {
      if (this.registry && typeof this.registry.get === "function") {
        const def = this.registry.get(itemId);
        if (def) return def.maxStack;
      }
      return Math.max(1, Number(fallbackMax || 99));
    }

    addItem(itemId, amount, maxStack) {
      if (!itemId || amount <= 0) return amount;
      const cap = this._resolveMaxStack(itemId, maxStack);
      let rem = Math.floor(amount);
      for (let i = 0; i < this.slots.length && rem > 0; i += 1) {
        const s = this.slots[i];
        if (s.itemId === itemId && s.qty < cap) {
          const take = Math.min(cap - s.qty, rem);
          s.qty += take;
          rem -= take;
        }
      }
      for (let i = 0; i < this.slots.length && rem > 0; i += 1) {
        const s = this.slots[i];
        if (!s.itemId) {
          const take = Math.min(cap, rem);
          s.itemId = itemId;
          s.qty = take;
          s.maxStack = cap;
          rem -= take;
        }
      }
      if (rem < amount) this._emit();
      return rem;
    }

    removeItem(itemId, amount) {
      if (!itemId || amount <= 0) return 0;
      let rem = Math.floor(amount);
      for (let i = this.slots.length - 1; i >= 0 && rem > 0; i -= 1) {
        const s = this.slots[i];
        if (s.itemId === itemId) {
          const take = Math.min(s.qty, rem);
          s.qty -= take;
          rem -= take;
          if (s.qty <= 0) { s.itemId = ""; s.qty = 0; }
        }
      }
      const removed = Math.floor(amount) - rem;
      if (removed > 0) this._emit();
      return removed;
    }

    countItem(itemId) {
      let total = 0;
      for (let i = 0; i < this.slots.length; i += 1) if (this.slots[i].itemId === itemId) total += this.slots[i].qty;
      return total;
    }
  }

  return SwarmInventoryManager;
}));
