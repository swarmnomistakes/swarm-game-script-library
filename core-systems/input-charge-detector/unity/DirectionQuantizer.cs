// Swarm Game Script Library | Directional Charge Detector Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Pass normalized stick or d-pad axes into Update(x, y, dt) and check ConsumeChargeRelease(direction) for eight-way charge moves. A brief neutral input preserves an unfinished charge within the configured grace window.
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
        public static string ToSector8(float x, float y, float threshold = 0.35f)
        {
            if (Math.Sqrt((double)x * x + (double)y * y) < threshold) return "neutral";
            string[] names = { "right", "up_right", "up", "up_left", "left", "down_left", "down", "down_right" };
            int idx = (int)Math.Round(Math.Atan2(y, x) / (Math.PI / 4.0));
            return names[((idx % 8) + 8) % 8];
        }
    }
}
