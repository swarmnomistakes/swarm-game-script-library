// Swarm Game Script Library | Behavior Tree Runner Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for BehaviorTreeRunner.cs.

using System;
using System.Collections.Generic;

public class AiBlackboard
{
    private readonly Dictionary<string, object> data = new Dictionary<string, object>();
    private readonly Dictionary<string, Type> schema = new Dictionary<string, Type>();

    public void Declare<T>(string key, T defaultValue = default(T))
    {
        schema[key] = typeof(T);
        data[key] = defaultValue;
    }

    public void Set(string key, object value)
    {
        Type expected;
        if (schema.TryGetValue(key, out expected))
        {
            if (value == null || !expected.IsInstanceOfType(value))
                throw new ArgumentException("AiBlackboard type mismatch for key: " + key);
        }
        data[key] = value;
    }

    public void SetTyped<T>(string key, T value)
    {
        if (!schema.ContainsKey(key)) schema[key] = typeof(T);
        Set(key, value);
    }

    public bool Has(string key) { return data.ContainsKey(key); }

    public object Get(string key, object fallback)
    {
        object v;
        return data.TryGetValue(key, out v) ? v : fallback;
    }

    public T GetTyped<T>(string key, T fallback = default(T))
    {
        object v;
        if (data.TryGetValue(key, out v) && v is T) return (T)v;
        return fallback;
    }

    public void Remove(string key) { data.Remove(key); }
}
