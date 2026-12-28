// Swarm Game Script Library | Cooldown Weighted Selector (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Add choices with Add(name, weight, cooldown, predicate), change them with SetWeight(name, weight) and SetPredicate(name, predicate), call Tick(dt) each frame, and call Pick() to choose an eligible action.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class CooldownSelector
    {
        private sealed class Entry
        {
            public string Name;
            public double Weight;
            public double Cooldown;
            public double Timer;
            public Func<bool> Predicate;
        }

        private readonly WeightedPool _pool;
        private readonly double _repeatPenalty;
        private readonly List<Entry> _entries = new List<Entry>();
        public string LastPicked { get; private set; }

        public CooldownSelector(uint seed = 2026, double repeatPenalty = 0.5)
        {
            _pool = new WeightedPool(seed);
            _repeatPenalty = Math.Max(0.0, Math.Min(1.0, repeatPenalty));
        }

        public void Add(string name, double weight = 1.0, double cooldown = 0.0, Func<bool> predicate = null)
        {
            _entries.Add(new Entry { Name = name, Weight = Math.Max(0.0, weight), Cooldown = Math.Max(0.0, cooldown), Timer = 0.0, Predicate = predicate });
        }

        public bool SetWeight(string name, double weight)
        {
            for (int i = 0; i < _entries.Count; i++) { if (_entries[i].Name == name) { _entries[i].Weight = Math.Max(0.0, weight); return true; } }
            return false;
        }

        public bool SetPredicate(string name, Func<bool> predicate)
        {
            for (int i = 0; i < _entries.Count; i++) { if (_entries[i].Name == name) { _entries[i].Predicate = predicate; return true; } }
            return false;
        }

        public void Tick(double dt)
        {
            double d = Math.Max(0.0, dt);
            for (int i = 0; i < _entries.Count; i++)
            {
                if (_entries[i].Timer > 0.0) _entries[i].Timer = Math.Max(0.0, _entries[i].Timer - d);
            }
        }

        public string Pick()
        {
            var weights = new List<double>(_entries.Count);
            for (int i = 0; i < _entries.Count; i++)
            {
                Entry e = _entries[i];
                bool ok = e.Timer <= 0.0 && e.Weight > 0.0 && (e.Predicate == null || e.Predicate());
                weights.Add(ok ? e.Weight * (e.Name == LastPicked ? _repeatPenalty : 1.0) : 0.0);
            }
            int idx = _pool.PickIndex(weights);
            if (idx < 0) return string.Empty;
            _entries[idx].Timer = _entries[idx].Cooldown;
            LastPicked = _entries[idx].Name;
            return LastPicked;
        }
    }
}
