// Swarm Game Script Library | Delta State Compressor (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use DeltaEncoder.cs alongside DeltaQuantize.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public static class DeltaEncoder
{
    public static Dictionary<string, float> Encode(Dictionary<string, float> prev, Dictionary<string, float> next, float eps = 0.001f)
    {
        var diff = new Dictionary<string, float>();
        foreach (var kv in next)
        {
            if (!prev.TryGetValue(kv.Key, out float oldVal) || Mathf.Abs(kv.Value - oldVal) > eps)
            {
                diff[kv.Key] = kv.Value;
            }
        }
        return diff;
    }

    public static Dictionary<string, float> Apply(Dictionary<string, float> baseState, Dictionary<string, float> diff)
    {
        var result = new Dictionary<string, float>(baseState);
        foreach (var kv in diff) result[kv.Key] = kv.Value;
        return result;
    }
}
