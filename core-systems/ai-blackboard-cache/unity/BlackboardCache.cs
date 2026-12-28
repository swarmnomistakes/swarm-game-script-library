// Swarm Game Script Library | Blackboard State Cache (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Write agent facts via SetValue(key, value, ttl, scope), update counters via Increment(key, amount, ttl, scope) and Decrement(key, amount, ttl, scope), call Tick(dt) to expire stale keys, and poll DrainDirty() for changes. Use SnapshotScopes() to read all named scopes separately. Combined snapshots keep unscoped values when a named scope has the same name.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class BlackboardCache
    {
        public const string DefaultScope = "global";
        private readonly Dictionary<string, Dictionary<string, BlackboardEntry>> _scopes =
            new Dictionary<string, Dictionary<string, BlackboardEntry>> { { DefaultScope, new Dictionary<string, BlackboardEntry>() } };
        private readonly HashSet<string> _dirty = new HashSet<string>();

        private static string DirtyId(string key, string scope) { return scope == DefaultScope ? key : scope + ":" + key; }

        public void SetValue(string key, object value, double? ttl = null, string scope = DefaultScope)
        {
            string s = string.IsNullOrEmpty(scope) ? DefaultScope : scope;
            Dictionary<string, BlackboardEntry> bucket;
            if (!_scopes.TryGetValue(s, out bucket)) { bucket = new Dictionary<string, BlackboardEntry>(); _scopes[s] = bucket; }
            BlackboardEntry prev;
            bool had = bucket.TryGetValue(key, out prev);
            bucket[key] = new BlackboardEntry(value, ttl);
            if (!had || !Equals(prev.Value, value)) _dirty.Add(DirtyId(key, s));
        }

        public object GetValue(string key, object fallback = null, string scope = DefaultScope)
        {
            string s = string.IsNullOrEmpty(scope) ? DefaultScope : scope;
            Dictionary<string, BlackboardEntry> bucket;
            BlackboardEntry entry;
            return (_scopes.TryGetValue(s, out bucket) && bucket.TryGetValue(key, out entry)) ? entry.Value : fallback;
        }

        public double Increment(string key, double amount = 1.0, double? ttl = null, string scope = DefaultScope)
        {
            if (double.IsNaN(amount) || double.IsInfinity(amount))
                throw new ArgumentException("Counter amount must be a finite number", "amount");
            string s = string.IsNullOrEmpty(scope) ? DefaultScope : scope;
            Dictionary<string, BlackboardEntry> bucket;
            if (!_scopes.TryGetValue(s, out bucket)) { bucket = new Dictionary<string, BlackboardEntry>(); _scopes[s] = bucket; }
            double cur = 0.0;
            BlackboardEntry entry;
            if (bucket.TryGetValue(key, out entry))
            {
                if (entry.Value is bool || !(entry.Value is int || entry.Value is long || entry.Value is float || entry.Value is double || entry.Value is short || entry.Value is byte || entry.Value is sbyte || entry.Value is ushort || entry.Value is uint || entry.Value is ulong || entry.Value is decimal))
                    throw new InvalidOperationException("Blackboard key is non-numeric: " + DirtyId(key, s));
                cur = Convert.ToDouble(entry.Value);
            }
            double next = cur + amount;
            bucket[key] = new BlackboardEntry(next, ttl ?? (entry != null ? entry.Ttl : null));
            _dirty.Add(DirtyId(key, s));
            return next;
        }

        public double Decrement(string key, double amount = 1.0, double? ttl = null, string scope = DefaultScope)
        {
            return Increment(key, -amount, ttl, scope);
        }

        public List<string> Tick(double dt)
        {
            var expired = new List<string>();
            foreach (var skv in _scopes)
            {
                var keys = new List<string>(skv.Value.Keys);
                for (int i = 0; i < keys.Count; i++)
                {
                    string k = keys[i];
                    if (skv.Value[k].Tick(dt))
                    {
                        skv.Value.Remove(k);
                        string did = DirtyId(k, skv.Key);
                        _dirty.Add(did);
                        expired.Add(did);
                    }
                }
            }
            return expired;
        }

        public List<string> DrainDirty()
        {
            var outList = new List<string>(_dirty);
            outList.Sort(StringComparer.Ordinal);
            _dirty.Clear();
            return outList;
        }

        public Dictionary<string, object> Snapshot(string scope = null)
        {
            var outMap = new Dictionary<string, object>();
            if (!string.IsNullOrEmpty(scope))
            {
                Dictionary<string, BlackboardEntry> b;
                if (_scopes.TryGetValue(scope, out b)) foreach (var kv in b) outMap[kv.Key] = kv.Value.Value;
                return outMap;
            }
            foreach (var kv in _scopes[DefaultScope]) outMap[kv.Key] = kv.Value.Value;
            foreach (var skv in _scopes)
            {
                if (skv.Key != DefaultScope && skv.Value.Count > 0)
                {
                    var sub = new Dictionary<string, object>();
                    foreach (var kv in skv.Value) sub[kv.Key] = kv.Value.Value;
                    if (!outMap.ContainsKey(skv.Key)) outMap[skv.Key] = sub;
                }
            }
            return outMap;
        }

        public Dictionary<string, Dictionary<string, object>> SnapshotScopes()
        {
            var result = new Dictionary<string, Dictionary<string, object>>();
            foreach (var skv in _scopes)
            {
                if (skv.Key == DefaultScope || skv.Value.Count == 0) continue;
                var sub = new Dictionary<string, object>();
                foreach (var kv in skv.Value) sub[kv.Key] = kv.Value.Value;
                result[skv.Key] = sub;
            }
            return result;
        }
    }
}
