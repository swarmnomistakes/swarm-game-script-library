// Swarm Game Script Library | Limiter and Soft Clipper Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure ceiling dBFS and attack/release ms, then process mono samples or float buffers through process(sample).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class GainMath
    {
        public static double DbToLinear(double db) { return Math.Pow(10.0, db / 20.0); }
        public static double LinearToDb(double val) { return 20.0 * Math.Log10(Math.Max(1e-9, Math.Abs(val))); }
        public static double SoftClipTanh(double x, double drive = 1.0) { return Math.Tanh(x * Math.Max(0.01, drive)); }
    }
}
