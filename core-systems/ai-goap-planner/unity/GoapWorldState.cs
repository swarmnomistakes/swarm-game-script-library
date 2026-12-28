// Swarm Game Script Library | GOAP Mini Planner Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with AddAction(name, cost, preconditions, effects), then call Plan(startState, goalState) to retrieve the lowest-cost plan or PlanWithStatus(startState, goalState) to also read the planning status.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;
using System.Text;

namespace SwarmGameScriptLibrary
{
    public static class GoapWorldState
    {
        public static bool Matches(Dictionary<string, bool> state, Dictionary<string, bool> req)
        {
            foreach (var kv in req)
            {
                bool val;
                if (!state.TryGetValue(kv.Key, out val) || val != kv.Value) return false;
            }
            return true;
        }

        public static Dictionary<string, bool> ApplyEffects(Dictionary<string, bool> state, Dictionary<string, bool> effects)
        {
            var nxt = new Dictionary<string, bool>(state);
            foreach (var kv in effects) nxt[kv.Key] = kv.Value;
            return nxt;
        }

        public static int MismatchCount(Dictionary<string, bool> state, Dictionary<string, bool> goal)
        {
            int count = 0;
            foreach (var kv in goal)
            {
                bool val;
                if (!state.TryGetValue(kv.Key, out val) || val != kv.Value) count++;
            }
            return count;
        }
        public static string Key(Dictionary<string, bool> state)
        {
            var keys = new List<string>(state.Keys);
            keys.Sort(StringComparer.Ordinal);
            var sb = new StringBuilder();
            for (int i = 0; i < keys.Count; i++)
            {
                string k = keys[i];
                sb.Append(k.Length).Append(':').Append(k).Append(state[k] ? '1' : '0');
            }
            return sb.ToString();
        }
    }
}
