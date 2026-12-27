// Swarm Game Script Library | Blackboard State Cache (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via set_value(key, value, ttl), call tick(dt) to expire stale keys, and poll drain_dirty() for changes.
//   2. Zero external dependencies and zero network calls.

using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class BlackboardCache
    {
        private readonly Dictionary<string, BlackboardEntry> _entries = new Dictionary<string, BlackboardEntry>();
        private readonly HashSet<string> _dirty = new HashSet<string>();

        public void SetValue(string key, object value, double? ttl = null)
        {
            BlackboardEntry prev;
            bool changed = !_entries.TryGetValue(key, out prev) || !Equals(prev.Value, value);
            _entries[key] = new BlackboardEntry(value, ttl);
            if (changed) _dirty.Add(key);
        }

        public object GetValue(string key, object fallback = null)
        {
            BlackboardEntry entry;
            return _entries.TryGetValue(key, out entry) ? entry.Value : fallback;
        }

        public List<string> Tick(double dt)
        {
            var expired = new List<string>();
            foreach (var kv in _entries)
            {
                if (kv.Value.Tick(dt)) expired.Add(kv.Key);
            }
            for (int i = 0; i < expired.Count; i++)
            {
                _entries.Remove(expired[i]);
                _dirty.Add(expired[i]);
            }
            return expired;
        }

        public List<string> DrainDirty()
        {
            var outList = new List<string>(_dirty);
            _dirty.Clear();
            return outList;
        }
    }
}
