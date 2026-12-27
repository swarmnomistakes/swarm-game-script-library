// Swarm Game Script Library | GOAP Mini Planner Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
//   2. Zero external dependencies and zero network calls.

using System.Collections.Generic;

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
    }
}
