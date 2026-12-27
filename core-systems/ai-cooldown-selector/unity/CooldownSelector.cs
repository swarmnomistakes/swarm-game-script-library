// Swarm Game Script Library | Cooldown Weighted Selector (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Add choices with weight and cooldown duration, tick(dt) each frame, and call pick() to choose an eligible action.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class CooldownSelector
    {
        private sealed class Option
        {
            public string Name;
            public double Weight;
            public double Cooldown;
            public double Timer;
        }

        private readonly WeightedPool _pool;
        private readonly double _repeatPenalty;
        private readonly List<Option> _entries = new List<Option>();
        private string _lastPicked = string.Empty;

        public CooldownSelector(uint seed = 2026u, double repeatPenalty = 0.5)
        {
            _pool = new WeightedPool(seed);
            _repeatPenalty = Math.Max(0.0, Math.Min(1.0, repeatPenalty));
        }

        public void Add(string name, double weight = 1.0, double cooldown = 0.0)
        {
            _entries.Add(new Option { Name = name, Weight = Math.Max(0.0, weight), Cooldown = Math.Max(0.0, cooldown) });
        }

        public void Tick(double dt)
        {
            double d = Math.Max(0.0, dt);
            for (int i = 0; i < _entries.Count; i++) _entries[i].Timer = Math.Max(0.0, _entries[i].Timer - d);
        }

        public string Pick()
        {
            var weights = new double[_entries.Count];
            for (int i = 0; i < _entries.Count; i++)
            {
                Option e = _entries[i];
                weights[i] = e.Timer > 0.0 ? 0.0 : e.Weight * (e.Name == _lastPicked ? _repeatPenalty : 1.0);
            }
            int idx = _pool.PickIndex(weights);
            if (idx < 0) return string.Empty;
            _entries[idx].Timer = _entries[idx].Cooldown;
            _lastPicked = _entries[idx].Name;
            return _lastPicked;
        }
    }
}
