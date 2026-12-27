// Swarm Game Script Library | Chord Combo Matcher (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register chord or sequence definitions, record button presses via press(token, time), and read matched combo ids.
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
            public string Kind;
            public List<string> Tokens;
            public double Window;
        }

        private readonly int _maxHistory;
        private readonly List<ComboToken> _history = new List<ComboToken>();
        private readonly List<ComboDef> _combos = new List<ComboDef>();

        public ChordMatcher(int maxHistory = 16) { _maxHistory = Math.Max(4, maxHistory); }

        public void RegisterSequence(string id, List<string> tokens, double window = 0.6)
        {
            _combos.Add(new ComboDef { Id = id, Kind = "seq", Tokens = new List<string>(tokens), Window = window });
        }

        public void RegisterChord(string id, List<string> tokens, double window = 0.12)
        {
            _combos.Add(new ComboDef { Id = id, Kind = "chord", Tokens = new List<string>(tokens), Window = window });
        }

        public List<string> Press(string token, double timestamp)
        {
            _history.Add(new ComboToken(token, timestamp));
            if (_history.Count > _maxHistory) _history.RemoveAt(0);
            var matched = new List<string>();
            for (int i = 0; i < _combos.Count; i++)
            {
                ComboDef c = _combos[i];
                if (c.Kind == "seq")
                {
                    if (_history.Count >= c.Tokens.Count)
                    {
                        int s = _history.Count - c.Tokens.Count;
                        bool ok = true;
                        for (int j = 0; j < c.Tokens.Count; j++)
                        {
                            if (_history[s + j].Name != c.Tokens[j]) { ok = false; break; }
                        }
                        if (ok && (timestamp - _history[s].Timestamp) <= c.Window) matched.Add(c.Id);
                    }
                }
                else
                {
                    var recent = new HashSet<string>();
                    for (int r = 0; r < _history.Count; r++)
                    {
                        if (timestamp - _history[r].Timestamp <= c.Window) recent.Add(_history[r].Name);
                    }
                    bool found = true;
                    for (int k = 0; k < c.Tokens.Count; k++)
                    {
                        if (!recent.Contains(c.Tokens[k])) { found = false; break; }
                    }
                    if (found) matched.Add(c.Id);
                }
            }
            return matched;
        }
    }
}
