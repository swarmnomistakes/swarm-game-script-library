// Swarm Game Script Library | Biquad Filter Math Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the filter with Configure(mode, cutoffHz, q, sampleRate), then pass PCM samples through Process(x).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class BiquadCoeffs
    {
        public static double[] Compute(string mode, double cutoffHz, double q, double sampleRate)
        {
            double sr = Math.Max(1.0, sampleRate);
            double fc = Math.Max(10.0, Math.Min(sr * 0.45, cutoffHz));
            double w0 = 2.0 * Math.PI * fc / sr;
            double cosW = Math.Cos(w0);
            double alpha = Math.Sin(w0) / (2.0 * Math.Max(0.1, q));
            double b0, b1, b2;
            if (mode == "highpass") { b0 = (1.0 + cosW) * 0.5; b1 = -(1.0 + cosW); b2 = (1.0 + cosW) * 0.5; }
            else if (mode == "bandpass") { b0 = alpha; b1 = 0.0; b2 = -alpha; }
            else if (mode == "notch") { b0 = 1.0; b1 = -2.0 * cosW; b2 = 1.0; }
            else { b0 = (1.0 - cosW) * 0.5; b1 = 1.0 - cosW; b2 = (1.0 - cosW) * 0.5; }
            double inv = 1.0 / (1.0 + alpha);
            return new[] { b0 * inv, b1 * inv, b2 * inv, (-2.0 * cosW) * inv, (1.0 - alpha) * inv };
        }
    }
}
