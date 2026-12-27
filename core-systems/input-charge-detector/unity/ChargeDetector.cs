// Swarm Game Script Library | Directional Charge Detector (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class ChargeDetector
    {
        private readonly float _requiredHold;
        private readonly float _releaseWindow;
        private readonly float _threshold;
        private string _holdDir = "neutral";
        private float _holdTime;
        private readonly Dictionary<string, float> _ready = new Dictionary<string, float>();

        public ChargeDetector(float requiredHold = 0.55f, float releaseWindow = 0.2f, float threshold = 0.35f)
        {
            _requiredHold = Math.Max(0.05f, requiredHold);
            _releaseWindow = Math.Max(0.02f, releaseWindow);
            _threshold = threshold;
        }

        public void Update(float x, float y, float dt)
        {
            float d = Math.Max(0.0f, dt);
            string cur = DirectionQuantizer.ToCardinal(x, y, _threshold);
            if (cur == _holdDir && cur != "neutral") _holdTime += d;
            else
            {
                if (_holdTime >= _requiredHold && _holdDir != "neutral") _ready[_holdDir] = _releaseWindow;
                _holdDir = cur;
                _holdTime = cur != "neutral" ? d : 0.0f;
            }
            var keys = new List<string>(_ready.Keys);
            for (int i = 0; i < keys.Count; i++)
            {
                string k = keys[i];
                _ready[k] -= d;
                if (_ready[k] <= 0.0f) _ready.Remove(k);
            }
        }

        public bool ConsumeChargeRelease(string direction) { return _ready.Remove(direction); }
    }
}
