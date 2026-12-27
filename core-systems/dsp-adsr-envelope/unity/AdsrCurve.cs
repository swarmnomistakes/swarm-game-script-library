// Swarm Game Script Library | ADSR Envelope Generator Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call Trigger() on note-on, GateOff() on note-off, and Step() once per audio sample to obtain gain in [0, 1].
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class AdsrCurve
    {
        public static double TimeToCoeff(double seconds, double sampleRate, double targetRatio = 0.0001)
        {
            double samples = Math.Max(1.0, seconds * sampleRate);
            return Math.Exp(-Math.Log((1.0 + targetRatio) / targetRatio) / samples);
        }

        public static double DbToLinear(double db)
        {
            return Math.Pow(10.0, db / 20.0);
        }
    }
}
