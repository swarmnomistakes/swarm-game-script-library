// Swarm Game Script Library | Network Snapshot Buffer (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use SnapshotBuffer.cs alongside SnapshotLerp.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public class SnapshotBuffer
{
    public readonly int Capacity;
    private readonly List<(float Time, Vector2 Pos)> _items = new List<(float, Vector2)>();

    public SnapshotBuffer(int capacity = 32)
    {
        Capacity = Mathf.Max(2, capacity);
    }

    public void Push(float tickTime, Vector2 pos)
    {
        bool inserted = false;
        for (int i = 0; i < _items.Count; i++)
        {
            if (_items[i].Time == tickTime)
            {
                _items[i] = (tickTime, pos);
                inserted = true;
                break;
            }
            if (tickTime < _items[i].Time)
            {
                _items.Insert(i, (tickTime, pos));
                inserted = true;
                break;
            }
        }
        if (!inserted) _items.Add((tickTime, pos));
        while (_items.Count > Capacity) _items.RemoveAt(0);
    }

    public Vector2 Sample(float renderTime) => SnapshotLerp.Sample(_items, renderTime);
}
