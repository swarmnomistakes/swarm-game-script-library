// Swarm Game Script Library | Branching Dialogue Graph Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for DialogueRunner.cs.

using System.Collections.Generic;

public static class DialogueConditions
{
    public static bool Matches(Dictionary<string, bool> required, Dictionary<string, bool> flags)
    {
        if (required == null || required.Count == 0) return true;
        if (flags == null) return false;
        foreach (KeyValuePair<string, bool> kv in required)
        {
            bool val;
            if (!flags.TryGetValue(kv.Key, out val) || val != kv.Value) return false;
        }
        return true;
    }
}
