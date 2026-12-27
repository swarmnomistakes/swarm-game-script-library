// Swarm Game Script Library | Stackable Inventory Manager (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach InventoryManager to a player or chest GameObject.
//   2. Call AddItem(itemId, amount, maxStack) and RemoveItem(itemId, amount).

using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class InventorySlot
{
    public string itemId = "";
    public int quantity = 0;
    public int maxStack = 99;
    public bool IsEmpty { get { return string.IsNullOrEmpty(itemId) || quantity <= 0; } }
}

public class InventoryManager : MonoBehaviour
{
    [SerializeField] private int slotCount = 20;
    [SerializeField] private List<InventorySlot> slots = new List<InventorySlot>();

    public event Action OnInventoryChanged;

    private void Awake() { EnsureSlots(); }

    public void EnsureSlots()
    {
        while (slots.Count < slotCount) slots.Add(new InventorySlot());
    }

    public int AddItem(string itemId, int amount, int maxStack)
    {
        if (string.IsNullOrEmpty(itemId) || amount <= 0) return amount;
        EnsureSlots();
        int remaining = amount;
        int cap = Mathf.Max(1, maxStack);
        for (int i = 0; i < slots.Count && remaining > 0; i++)
        {
            if (slots[i].itemId == itemId && slots[i].quantity < cap)
            {
                int add = Mathf.Min(cap - slots[i].quantity, remaining);
                slots[i].quantity += add;
                remaining -= add;
            }
        }
        for (int i = 0; i < slots.Count && remaining > 0; i++)
        {
            if (slots[i].IsEmpty)
            {
                int add = Mathf.Min(cap, remaining);
                slots[i].itemId = itemId;
                slots[i].quantity = add;
                slots[i].maxStack = cap;
                remaining -= add;
            }
        }
        if (remaining < amount && OnInventoryChanged != null) OnInventoryChanged();
        return remaining;
    }

    public int RemoveItem(string itemId, int amount)
    {
        if (string.IsNullOrEmpty(itemId) || amount <= 0) return 0;
        int remaining = amount;
        for (int i = slots.Count - 1; i >= 0 && remaining > 0; i--)
        {
            if (slots[i].itemId == itemId)
            {
                int take = Mathf.Min(slots[i].quantity, remaining);
                slots[i].quantity -= take;
                remaining -= take;
                if (slots[i].quantity <= 0) { slots[i].itemId = ""; slots[i].quantity = 0; }
            }
        }
        int removed = amount - remaining;
        if (removed > 0 && OnInventoryChanged != null) OnInventoryChanged();
        return removed;
    }

    public int CountItem(string itemId)
    {
        int total = 0;
        for (int i = 0; i < slots.Count; i++) if (slots[i].itemId == itemId) total += slots[i].quantity;
        return total;
    }
}
