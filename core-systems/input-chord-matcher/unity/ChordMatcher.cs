// Swarm Game Script Library | Chord Combo Matcher (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chords with RegisterChord(id, tokens, window, cooldownSec) or sequences with RegisterSequence(id, tokens, window, cooldownSec), then record button presses via Press(token, timestamp) and read matched combo ids. Returns an array containing the longest matched combo id, or an empty array when nothing matches.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class ChordMatcher
    {
        private sealed class ComboDef
        {
            public string Id;
            public bool IsChord;
            public List<string> Tokens;
            public double Window;
            public double Cooldown;
        }

        private readonly int _maxHistory;
        private readonly List<ComboToken> _history = new List<ComboToken>();
        private readonly List<ComboDef> _combos = new List<ComboDef>();
        private readonly Dictionary<string, double> _lastFired = new Dictionary<string, double>();

        public ChordMatcher(int maxHistory = 16) { _maxHistory = Math.Max(4, maxHistory); }

        public void RegisterSequence(string id, List<string> tokens, double window = 0.6, double cooldownSec = 0.0)
        {
            _combos.Add(new ComboDef { Id = id, IsChord = false, Tokens = new List<string>(tokens), Window = window, Cooldown = Math.Max(0.0, cooldownSec) });
        }

        public void RegisterChord(string id, List<string> tokens, double window = 0.12, double cooldownSec = 0.0)
        {
            var uniq = new List<string>(new HashSet<string>(tokens));
            _combos.Add(new ComboDef { Id = id, IsChord = true, Tokens = uniq, Window = window, Cooldown = Math.Max(0.0, cooldownSec) });
        }

        private bool OnCooldown(ComboDef combo, double ts)
        {
            if (combo.Cooldown <= 0.0) return false;
            double last;
            return _lastFired.TryGetValue(combo.Id, out last) && (ts - last) < combo.Cooldown;
        }

        public List<string> Press(string token, double timestamp)
        {
            _history.Add(new ComboToken(token, timestamp));
            if (_history.Count > _maxHistory) _history.RemoveRange(0, _history.Count - _maxHistory);
            var ordered = new List<ComboDef>(_combos.Count);
            for (int n = 0; n < _combos.Count; n++)
            {
                int at = ordered.Count;
                while (at > 0 && ordered[at - 1].Tokens.Count < _combos[n].Tokens.Count) at--;
                ordered.Insert(at, _combos[n]);
            }
            for (int i = 0; i < ordered.Count; i++)
            {
                ComboDef c = ordered[i];
                if (OnCooldown(c, timestamp)) continue;
                if (!c.IsChord)
                {
                    int len = c.Tokens.Count;
                    if (len > 0 && _history.Count >= len)
                    {
                        int start = _history.Count - len;
                        bool ok = true;
                        for (int j = 0; j < len; j++) { if (_history[start + j].Name != c.Tokens[j]) { ok = false; break; } }
                        if (ok && (_history[_history.Count - 1].Timestamp - _history[start].Timestamp) <= c.Window)
                        {
                            _history.RemoveRange(start, len);
                            _lastFired[c.Id] = timestamp;
                            return new List<string> { c.Id };
                        }
                    }
                }
                else
                {
                    if (!c.Tokens.Contains(token)) continue;
                    var matched = new Dictionary<string, int>();
                    for (int idx = _history.Count - 1; idx >= 0; idx--)
                    {
                        ComboToken item = _history[idx];
                        if (timestamp - item.Timestamp > c.Window) break;
                        if (c.Tokens.Contains(item.Name) && !matched.ContainsKey(item.Name))
                        {
                            matched[item.Name] = idx;
                            if (matched.Count == c.Tokens.Count) break;
                        }
                    }
                    if (matched.Count == c.Tokens.Count)
                    {
                        for (int r = _history.Count - 1; r >= 0; r--)
                        {
                            if (c.Tokens.Contains(_history[r].Name) && timestamp - _history[r].Timestamp <= c.Window)
                                _history.RemoveAt(r);
                        }
                        _lastFired[c.Id] = timestamp;
                        return new List<string> { c.Id };
                    }
                }
            }
            return new List<string>();
        }
    }
}
