// Swarm Game Script Library | Directional Charge Detector (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into Update(x, y, dt) and check ConsumeChargeRelease(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class ChargeDetector
    {
        public float RequiredHold { get; set; }
        public float ReleaseWindow { get; set; }
        public float Threshold { get; set; }
        public float NeutralGrace { get; set; }
        private string _holdDir = "neutral";
        private float _holdTime;
        private float _neutralElapsed;
        private readonly Dictionary<string, float> _ready = new Dictionary<string, float>();

        public ChargeDetector(float requiredHold = 0.55f, float releaseWindow = 0.2f, float threshold = 0.35f, float neutralGrace = 0.08f)
        {
            RequiredHold = Math.Max(0.05f, requiredHold);
            ReleaseWindow = Math.Max(0.02f, releaseWindow);
            Threshold = threshold;
            NeutralGrace = Math.Max(0f, neutralGrace);
        }

        public string Update(float x, float y, float dt)
        {
            float d = Math.Max(0f, dt);
            var keys = new List<string>(_ready.Keys);
            for (int i = 0; i < keys.Count; i++)
            {
                string k = keys[i];
                _ready[k] -= d;
                if (_ready[k] <= 0f) _ready.Remove(k);
            }
            string cur = DirectionQuantizer.ToSector8(x, y, Threshold);
            if (cur == "neutral")
            {
                if (_holdDir != "neutral")
                {
                    if (_holdTime >= RequiredHold)
                    {
                        _ready[_holdDir] = ReleaseWindow;
                        _holdDir = "neutral";
                        _holdTime = 0f;
                        _neutralElapsed = 0f;
                    }
                    else
                    {
                        _neutralElapsed += d;
                        if (_neutralElapsed > NeutralGrace)
                        {
                            _holdDir = "neutral";
                            _holdTime = 0f;
                            _neutralElapsed = 0f;
                        }
                    }
                }
            }
            else if (cur == _holdDir)
            {
                _neutralElapsed = 0f;
                _holdTime += d;
            }
            else
            {
                if (_holdDir != "neutral" && _holdTime >= RequiredHold) _ready[_holdDir] = ReleaseWindow;
                _holdDir = cur;
                _holdTime = d;
                _neutralElapsed = 0f;
            }
            return cur;
        }

        public bool ConsumeChargeRelease(string direction)
        {
            float rem;
            if (_ready.TryGetValue(direction, out rem) && rem > 0f) { _ready.Remove(direction); return true; }
            return false;
        }
    }
}
