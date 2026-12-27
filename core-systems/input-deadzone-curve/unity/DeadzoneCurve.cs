// Swarm Game Script Library | Analog Deadzone Curve (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone and exponent, then pass raw (x, y) stick coordinates into process(x, y, dt).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class DeadzoneCurve
    {
        public float Inner { get; set; }
        public float Outer { get; set; }
        public float Exponent { get; set; }
        public float DigitalThreshold { get; set; }
        public float Smoothing { get; set; }
        public float X { get; private set; }
        public float Y { get; private set; }

        public DeadzoneCurve(float inner = 0.15f, float outer = 0.95f, float exponent = 1.5f, float digitalThreshold = 0.65f, float smoothing = 12.0f)
        {
            Inner = Math.Max(0.0f, Math.Min(0.9f, inner));
            Outer = Math.Max(Inner + 0.05f, Math.Min(1.0f, outer));
            Exponent = Math.Max(0.1f, exponent);
            DigitalThreshold = Math.Max(0.1f, Math.Min(1.0f, digitalThreshold));
            Smoothing = Math.Max(0.0f, smoothing);
        }

        public float[] Process(float rawX, float rawY, float dt = 0.016f)
        {
            float[] dz = StickMath.ApplyRadialDeadzone(rawX, rawY, Inner, Outer);
            float[] c = StickMath.ApplyExponent(dz[0], dz[1], Exponent);
            if (Smoothing > 0.0f && dt > 0.0f)
            {
                float alpha = Math.Min(1.0f, Smoothing * dt);
                X += (c[0] - X) * alpha;
                Y += (c[1] - Y) * alpha;
            }
            else
            {
                X = c[0];
                Y = c[1];
            }
            return new[] { X, Y };
        }
    }
}
