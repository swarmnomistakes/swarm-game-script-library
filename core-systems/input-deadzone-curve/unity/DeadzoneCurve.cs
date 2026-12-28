// Swarm Game Script Library | Analog Deadzone Curve (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure inner/outer deadzone, exponent, and radial or axial mode, then pass raw stick coordinates into Process(rawX, rawY, dt).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class DeadzoneCurve
    {
        public float Inner { get; set; } = 0.15f;
        public float Outer { get; set; } = 0.95f;
        public float Exponent { get; set; } = 1.5f;
        public float DigitalThreshold { get; set; } = 0.65f;
        public float Smoothing { get; set; } = 12.0f;
        public string Mode { get; set; } = "radial";
        public float X { get; private set; }
        public float Y { get; private set; }

        public DeadzoneCurve(float inner = 0.15f, float outer = 0.95f, float exponent = 1.5f, float digitalThreshold = 0.65f, float smoothing = 12.0f, string mode = "radial")
        {
            Inner = Math.Max(0.0f, Math.Min(0.9f, inner));
            Outer = Math.Max(Inner + 0.05f, Math.Min(1.0f, outer));
            Exponent = Math.Max(0.1f, exponent);
            DigitalThreshold = Math.Max(0.1f, Math.Min(1.0f, digitalThreshold));
            Smoothing = Math.Max(0.0f, smoothing);
            Mode = mode == "axial" ? "axial" : "radial";
        }

        public float[] Process(float rawX, float rawY, float dt = 0.016f)
        {
            float cx, cy;
            if (Mode == "axial")
            {
                float[] dz = StickMath.ApplyAxialDeadzone(rawX, rawY, Inner, Outer);
                cx = dz[0] == 0f ? 0f : Math.Sign(dz[0]) * (float)Math.Pow(Math.Abs(dz[0]), Exponent);
                cy = dz[1] == 0f ? 0f : Math.Sign(dz[1]) * (float)Math.Pow(Math.Abs(dz[1]), Exponent);
            }
            else
            {
                float[] rdz = StickMath.ApplyRadialDeadzone(rawX, rawY, Inner, Outer);
                float[] curved = StickMath.ApplyExponent(rdz[0], rdz[1], Exponent);
                cx = curved[0]; cy = curved[1];
            }
            if (Smoothing > 0f && dt > 0f)
            {
                float alpha = Math.Min(1.0f, Smoothing * dt);
                X += (cx - X) * alpha;
                Y += (cy - Y) * alpha;
            }
            else { X = cx; Y = cy; }
            return new float[] { X, Y };
        }
    }
}
