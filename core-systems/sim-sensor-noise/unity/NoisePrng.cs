// Swarm Game Script Library | Sensor Noise Emulator Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Instantiate with a fixed seed and noise profile, then pass ground-truth readings into Sample(groundTruth, dt).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class NoisePrng
    {
        private uint _state;

        public NoisePrng(uint seed = 1337u)
        {
            _state = seed == 0u ? 1u : seed;
        }

        public double NextUniform()
        {
            unchecked { _state = 1664525u * _state + 1013904223u; }
            return (_state + 1.0) / 4294967297.0;
        }

        public double NextGaussian(double mean = 0.0, double stdDev = 1.0)
        {
            double u1 = Math.Max(1e-12, NextUniform());
            double u2 = NextUniform();
            return mean + Math.Sqrt(-2.0 * Math.Log(u1)) * Math.Cos(2.0 * Math.PI * u2) * stdDev;
        }
    }
}
