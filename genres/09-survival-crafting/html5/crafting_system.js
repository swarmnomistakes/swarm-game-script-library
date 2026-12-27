// Swarm Game Script Library | Recipe Crafting System (HTML5, javascript)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Include crafting_system.js alongside survival_vitals.js or require it in Node.
//   2. Call registerRecipe(id, ingredients, outputId, qty) and craft(id, bag).

(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SwarmCraftingSystem = factory();
}(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  class SwarmCraftingSystem {
    constructor() { this.recipes = new Map(); }

    registerRecipe(id, ingredients, outputId, outputQty) {
      this.recipes.set(String(id), {
        ingredients: Object.assign({}, ingredients || {}),
        outputId: String(outputId),
        outputQty: Math.max(1, Number(outputQty || 1))
      });
      return this;
    }

    canCraft(id, bag) {
      const r = this.recipes.get(id);
      if (!r || !bag) return false;
      for (const k of Object.keys(r.ingredients)) {
        if (Number(bag[k] || 0) < Number(r.ingredients[k])) return false;
      }
      return true;
    }

    craft(id, bag) {
      if (!this.canCraft(id, bag)) return false;
      const r = this.recipes.get(id);
      for (const k of Object.keys(r.ingredients)) bag[k] = Number(bag[k] || 0) - Number(r.ingredients[k]);
      bag[r.outputId] = Number(bag[r.outputId] || 0) + r.outputQty;
      return true;
    }
  }

  return SwarmCraftingSystem;
}));
