// Swarm Game Script Library | Analog Deadzone Curve Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class StickMath
    {
        public static float[] ApplyRadialDeadzone(float x, float y, float inner = 0.15f, float outer = 0.95f)
        {
            float mag = (float)Math.Sqrt(x * x + y * y);
            if (mag <= inner || mag <= 1e-6f) return new[] { 0.0f, 0.0f };
            float norm = Math.Max(0.0f, Math.Min(1.0f, (mag - inner) / Math.Max(1e-6f, outer - inner)));
            return new[] { (x / mag) * norm, (y / mag) * norm };
        }

        public static float[] ApplyExponent(float x, float y, float exponent = 1.5f)
        {
            float mag = (float)Math.Sqrt(x * x + y * y);
            if (mag <= 1e-6f) return new[] { 0.0f, 0.0f };
            float curved = (float)Math.Pow(Math.Min(1.0f, mag), Math.Max(0.1f, exponent));
            return new[] { (x / mag) * curved, (y / mag) * curved };
        }
    }
}
