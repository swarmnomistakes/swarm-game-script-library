// Swarm Game Script Library | Recipe Crafting System (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach CraftingSystem to a workbench or player GameObject.
//   2. Register recipes and call TryCraft(recipeId, resourceCounts).

using System;
using System.Collections.Generic;
using UnityEngine;

public class CraftingRecipe
{
    public string recipeId;
    public string outputId;
    public int outputQuantity;
    public Dictionary<string, int> ingredients = new Dictionary<string, int>();
}

public class CraftingSystem : MonoBehaviour
{
    private readonly Dictionary<string, CraftingRecipe> recipes = new Dictionary<string, CraftingRecipe>();
    public event Action<string, int> OnItemCrafted;

    public void RegisterRecipe(CraftingRecipe recipe)
    {
        if (recipe != null && !string.IsNullOrEmpty(recipe.recipeId)) recipes[recipe.recipeId] = recipe;
    }

    public bool CanCraft(string recipeId, Dictionary<string, int> bag)
    {
        CraftingRecipe recipe;
        if (bag == null || !recipes.TryGetValue(recipeId, out recipe)) return false;
        foreach (KeyValuePair<string, int> req in recipe.ingredients)
        {
            int owned;
            if (!bag.TryGetValue(req.Key, out owned) || owned < req.Value) return false;
        }
        return true;
    }

    public bool TryCraft(string recipeId, Dictionary<string, int> bag)
    {
        if (!CanCraft(recipeId, bag)) return false;
        CraftingRecipe recipe = recipes[recipeId];
        foreach (KeyValuePair<string, int> req in recipe.ingredients) bag[req.Key] -= req.Value;
        int qty = Mathf.Max(1, recipe.outputQuantity);
        bag[recipe.outputId] = (bag.ContainsKey(recipe.outputId) ? bag[recipe.outputId] : 0) + qty;
        if (OnItemCrafted != null) OnItemCrafted(recipe.outputId, qty);
        return true;
    }
}
