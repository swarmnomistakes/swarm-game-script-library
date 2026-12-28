// Swarm Game Script Library | Blackboard State Cache Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via SetValue(key, value, ttl, scope), update counters via Increment(key, amount, ttl, scope) and Decrement(key, amount, ttl, scope), call Tick(dt) to expire stale keys, and poll DrainDirty() for changes. Use SnapshotScopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class BlackboardEntry
    {
        public object Value { get; set; }
        public double? Ttl { get; set; }

        public BlackboardEntry(object value, double? ttl = null)
        {
            Value = value;
            Ttl = ttl.HasValue ? (double?)Math.Max(0.0, ttl.Value) : null;
        }

        public bool Tick(double dt)
        {
            if (!Ttl.HasValue) return false;
            Ttl = Ttl.Value - Math.Max(0.0, dt);
            return Ttl.Value <= 0.0;
        }
    }
}
