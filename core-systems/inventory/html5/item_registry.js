// Swarm Game Script Library | Inventory Item Registry (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include item_registry.js before inventory_manager.js or require it in Node.
//   2. Register items with registry.register({ id: 'potion', name: 'Potion', maxStack: 10 }).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmItemRegistry = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmItemRegistry {
    constructor() { this.items = new Map(); }
    register(def) {
      if (!def || !def.id) throw new Error("Item definition requires id");
      this.items.set(def.id, {
        id: String(def.id),
        name: String(def.name || def.id),
        maxStack: Math.max(1, Number(def.maxStack || 99)),
        weight: Math.max(0, Number(def.weight || 0)),
        value: Math.max(0, Number(def.value || 0)),
        category: String(def.category || "misc")
      });
      return this;
    }
    get(id) { return this.items.get(id) || null; }
    list() { return Array.from(this.items.values()); }
  }

  return SwarmItemRegistry;
}));
