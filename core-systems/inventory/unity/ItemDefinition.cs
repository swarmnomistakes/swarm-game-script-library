// Swarm Game Script Library | Inventory Item Definition (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Create item assets via Assets -> Create -> Swarm -> Item Definition.
//   2. Assign ItemDefinition assets when calling InventoryManager.AddItem().

using UnityEngine;

[CreateAssetMenu(fileName = "NewItem", menuName = "Swarm/Item Definition")]
public class ItemDefinition : ScriptableObject
{
    public string itemId = "item_default";
    public string displayName = "New Item";
    public int maxStack = 99;
    public float weight = 0.5f;
    public int value = 10;
}
