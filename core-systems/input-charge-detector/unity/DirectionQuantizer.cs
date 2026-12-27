// Swarm Game Script Library | Directional Charge Detector Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into update(x, y, dt) and check consume_charge_release(direction) for specials.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class DirectionQuantizer
    {
        public static string ToCardinal(float x, float y, float threshold = 0.35f)
        {
            if (Math.Abs(x) < threshold && Math.Abs(y) < threshold) return "neutral";
            if (Math.Abs(x) >= Math.Abs(y)) return x > 0.0f ? "right" : "left";
            return y > 0.0f ? "up" : "down";
        }
    }
}
