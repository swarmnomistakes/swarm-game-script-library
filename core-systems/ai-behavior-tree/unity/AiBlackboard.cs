// Swarm Game Script Library | Behavior Tree Runner Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for BehaviorTreeRunner.cs.

using System.Collections.Generic;

public class AiBlackboard
{
    private readonly Dictionary<string, object> data = new Dictionary<string, object>();

    public void Set(string key, object value) { data[key] = value; }
    public bool Has(string key) { return data.ContainsKey(key); }
    public object Get(string key, object fallback)
    {
        object v;
        return data.TryGetValue(key, out v) ? v : fallback;
    }
    public void Remove(string key) { data.Remove(key); }
}
