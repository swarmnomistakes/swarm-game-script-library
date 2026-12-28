// Swarm Game Script Library | Biquad Filter Math (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the filter with Configure(mode, cutoffHz, q, sampleRate), then pass PCM samples through Process(x).
//   2. Zero external dependencies and zero network calls.

namespace SwarmGameScriptLibrary
{
    public sealed class BiquadFilter
    {
        private double _b0 = 1.0, _b1, _b2, _a1, _a2, _z1, _z2;

        public BiquadFilter(string mode = "lowpass", double cutoffHz = 1200.0, double q = 0.707, double sampleRate = 44100.0)
        {
            Configure(mode, cutoffHz, q, sampleRate);
        }

        public void Configure(string mode, double cutoffHz, double q, double sampleRate)
        {
            double[] c = BiquadCoeffs.Compute(mode, cutoffHz, q, sampleRate);
            _b0 = c[0]; _b1 = c[1]; _b2 = c[2]; _a1 = c[3]; _a2 = c[4];
        }

        public void Reset() { _z1 = 0.0; _z2 = 0.0; }

        public double Process(double x)
        {
            double y = _b0 * x + _z1;
            _z1 = _b1 * x - _a1 * y + _z2;
            _z2 = _b2 * x - _a2 * y;
            return y;
        }
    }
}
