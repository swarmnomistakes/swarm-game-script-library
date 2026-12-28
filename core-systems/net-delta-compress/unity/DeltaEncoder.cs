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
    public const string RemovedPrefix = "__removed:";

    private const string EscapedMarker = "__swarm_delta_escaped_v2__";

    private static bool NeedsEscaping(string key)
    {
        return key.StartsWith(RemovedPrefix, System.StringComparison.Ordinal) || key == EscapedMarker;
    }

    public static Dictionary<string, float> Encode(Dictionary<string, float> prev, Dictionary<string, float> next, float eps = 0.001f)
    {
        bool escaped = false;
        foreach (string key in prev.Keys) if (NeedsEscaping(key)) escaped = true;
        foreach (string key in next.Keys) if (NeedsEscaping(key)) escaped = true;
        var diff = new Dictionary<string, float>();
        if (escaped) diff[EscapedMarker] = 1f;
        foreach (var kv in next)
        {
            if (!prev.TryGetValue(kv.Key, out float oldVal) || Mathf.Abs(kv.Value - oldVal) > eps ||
                    (float.IsNaN(kv.Value) != float.IsNaN(oldVal)))
                diff[escaped ? "s:" + kv.Key : kv.Key] = kv.Value;
        }
        foreach (var kv in prev)
        {
            if (!next.ContainsKey(kv.Key))
                diff[escaped ? "d:" + kv.Key : RemovedPrefix + kv.Key] = float.NaN;
        }
        return diff;
    }

    public static Dictionary<string, float> Apply(Dictionary<string, float> baseState, Dictionary<string, float> diff)
    {
        var outState = new Dictionary<string, float>(baseState);
        if (diff.ContainsKey(EscapedMarker))
        {
            foreach (var kv in diff)
            {
                if (kv.Key.StartsWith("s:", System.StringComparison.Ordinal))
                    outState[kv.Key.Substring(2)] = kv.Value;
            }
            foreach (var kv in diff)
            {
                if (kv.Key.StartsWith("d:", System.StringComparison.Ordinal))
                    outState.Remove(kv.Key.Substring(2));
            }
            return outState;
        }
        foreach (var kv in diff)
        {
            if (kv.Key.StartsWith(RemovedPrefix, System.StringComparison.Ordinal) && float.IsNaN(kv.Value))
                outState.Remove(kv.Key.Substring(RemovedPrefix.Length));
            else
                outState[kv.Key] = kv.Value;
        }
        return outState;
    }
}
