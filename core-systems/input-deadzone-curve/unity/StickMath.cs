// Swarm Game Script Library | Analog Deadzone Curve Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into Process(rawX, rawY, dt).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class StickMath
    {
        public static float[] ApplyRadialDeadzone(float x, float y, float inner = 0.15f, float outer = 0.95f)
        {
            float mag = (float)Math.Sqrt(x * x + y * y);
            if (mag <= inner || mag <= 1e-6f) return new float[] { 0f, 0f };
            float norm = Math.Min(1f, (mag - inner) / Math.Max(1e-6f, outer - inner));
            return new float[] { (x / mag) * norm, (y / mag) * norm };
        }

        public static float[] ApplyAxialDeadzone(float x, float y, float inner = 0.15f, float outer = 0.95f)
        {
            float span = Math.Max(1e-6f, outer - inner);
            float ax = Math.Abs(x) <= inner ? 0f : Math.Sign(x) * Math.Min(1f, (Math.Abs(x) - inner) / span);
            float ay = Math.Abs(y) <= inner ? 0f : Math.Sign(y) * Math.Min(1f, (Math.Abs(y) - inner) / span);
            return new float[] { ax, ay };
        }

        public static float[] ApplyExponent(float x, float y, float exponent = 1.5f)
        {
            float mag = (float)Math.Sqrt(x * x + y * y);
            if (mag <= 1e-6f) return new float[] { 0f, 0f };
            float curved = (float)Math.Pow(Math.Min(1f, mag), Math.Max(0.1f, exponent));
            return new float[] { (x / mag) * curved, (y / mag) * curved };
        }
    }
}
