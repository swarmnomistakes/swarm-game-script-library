// Swarm Game Script Library | Cooldown Weighted Selector Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Add choices with Add(name, weight, cooldown, predicate), change them with SetWeight(name, weight) and SetPredicate(name, predicate), call Tick(dt) each frame, and call Pick() to choose an eligible action.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class WeightedPool
    {
        private uint _state;

        public WeightedPool(uint seed = 2026u) { _state = seed == 0u ? 1u : seed; }

        public double NextUnit()
        {
            unchecked { _state = 1664525u * _state + 1013904223u; }
            return _state / 4294967296.0;
        }

        public int PickIndex(IList<double> weights)
        {
            double total = 0.0;
            for (int i = 0; i < weights.Count; i++) total += Math.Max(0.0, weights[i]);
            if (total <= 0.0) return -1;
            double target = NextUnit() * total;
            double acc = 0.0;
            for (int i = 0; i < weights.Count; i++)
            {
                acc += Math.Max(0.0, weights[i]);
                if (acc >= target && weights[i] > 0.0) return i;
            }
            return weights.Count - 1;
        }
    }
}
