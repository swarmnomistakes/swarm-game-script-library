// Swarm Game Script Library | Sensor Noise Emulator (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into Sample(groundTruth, dt).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class SensorNoise
    {
        private readonly NoisePrng _prng;
        public double StdDev { get; set; }
        public double DriftRate { get; set; }
        public double StepSize { get; set; }
        public double MinVal { get; set; } = -1e9;
        public double MaxVal { get; set; } = 1e9;
        public double Bias { get; private set; }

        public SensorNoise(uint seed = 1337u, double stdDev = 0.05)
        {
            _prng = new NoisePrng(seed);
            StdDev = Math.Max(0.0, stdDev);
        }

        public double Sample(double groundTruth, double dt = 0.01)
        {
            Bias += DriftRate * dt;
            double v = groundTruth + Bias + _prng.NextGaussian(0.0, StdDev);
            if (StepSize > 0.0) v = Math.Round(v / StepSize) * StepSize;
            if (v < MinVal) return MinVal;
            if (v > MaxVal) return MaxVal;
            return v;
        }
    }
}
