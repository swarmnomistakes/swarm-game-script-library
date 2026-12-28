// Swarm Game Script Library | Generic Object Pool Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for ObjectPool.cs.

using System;
using System.Collections.Generic;

public class PoolTtlTracker
{
    private readonly Dictionary<int, float> ttls = new Dictionary<int, float>();
    private readonly Dictionary<int, Action> recycleActions = new Dictionary<int, Action>();

    public void Track(int id, float sec, Action onRecycle = null)
    {
        ttls[id] = sec;
        if (onRecycle != null) recycleActions[id] = onRecycle;
    }

    public List<int> Tick(float dt)
    {
        List<int> expired = new List<int>();
        List<int> keys = new List<int>(ttls.Keys);
        for (int i = 0; i < keys.Count; i++)
        {
            int k = keys[i];
            float left = ttls[k] - dt;
            if (left <= 0f)
            {
                expired.Add(k);
                Action recycle;
                if (recycleActions.TryGetValue(k, out recycle) && recycle != null) recycle();
                ttls.Remove(k);
                recycleActions.Remove(k);
            }
            else
            {
                ttls[k] = left;
            }
        }
        return expired;
    }
}
