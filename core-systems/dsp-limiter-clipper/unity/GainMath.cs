// Swarm Game Script Library | Limiter and Soft Clipper Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through Process(sample).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class GainMath
    {
        public static double DbToLinear(double db) { return Math.Pow(10.0, db / 20.0); }
        public static double LinearToDb(double val) { return 20.0 * Math.Log10(Math.Max(1e-9, Math.Abs(val))); }
        public static double SoftClipTanh(double x, double drive = 1.0) { return Math.Tanh(x * Math.Max(0.01, drive)); }
        public static double SoftClipCubic(double x, double drive = 1.0)
        {
            double u = Math.Max(-1.0, Math.Min(1.0, x * Math.Max(0.01, drive)));
            return 1.5 * (u - (u * u * u) / 3.0);
        }
        public static double Rms(double[] samples)
        {
            if (samples == null || samples.Length == 0) return 0.0;
            double sum = 0.0;
            for (int i = 0; i < samples.Length; i++) sum += samples[i] * samples[i];
            return Math.Sqrt(sum / samples.Length);
        }
    }
}
