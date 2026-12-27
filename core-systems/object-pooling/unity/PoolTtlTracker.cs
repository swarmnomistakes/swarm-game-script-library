// Swarm Game Script Library | Generic Object Pool Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for ObjectPool.cs.

using System.Collections.Generic;

public class PoolTtlTracker
{
    private readonly Dictionary<int, float> ttls = new Dictionary<int, float>();
    public void Track(int id, float sec) { ttls[id] = sec; }
    public List<int> Tick(float dt)
    {
        List<int> expired = new List<int>();
        List<int> keys = new List<int>(ttls.Keys);
        for (int i = 0; i < keys.Count; i++)
        {
            int k = keys[i];
            float left = ttls[k] - dt;
            if (left <= 0f) { expired.Add(k); ttls.Remove(k); }
            else ttls[k] = left;
        }
        return expired;
    }
}
