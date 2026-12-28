// Swarm Game Script Library | Limiter and Soft Clipper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure the ceiling and attack/release times, select tanh or cubic clipping, then pass each mono sample through Process(sample).
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class LimiterClipper
    {
        private readonly double _ceiling;
        private readonly double _attackCoeff;
        private readonly double _releaseCoeff;
        public double Drive { get; set; }
        public bool SoftClip { get; set; }
        public double Envelope { get; private set; }
        public string ClipMode { get; set; } = "tanh";

        public LimiterClipper(double sampleRate = 44100.0, double ceilingDb = -1.0, double attackMs = 2.0, double releaseMs = 60.0, double drive = 1.0, bool softClip = true, string clipMode = "tanh")
        {
            _ceiling = GainMath.DbToLinear(ceilingDb);
            _attackCoeff = Math.Exp(-1.0 / Math.Max(1.0, sampleRate * (attackMs / 1000.0)));
            _releaseCoeff = Math.Exp(-1.0 / Math.Max(1.0, sampleRate * (releaseMs / 1000.0)));
            Drive = Math.Max(0.1, drive);
            SoftClip = softClip;
            ClipMode = clipMode == "cubic" ? "cubic" : "tanh";
        }

        public double Process(double sample)
        {
            double x = sample * Drive;
            if (SoftClip) x = ClipMode == "cubic" ? GainMath.SoftClipCubic(x, 1.0) : GainMath.SoftClipTanh(x, 1.0);
            double mag = Math.Abs(x);
            double c = mag > Envelope ? _attackCoeff : _releaseCoeff;
            Envelope = c * Envelope + (1.0 - c) * mag;
            double gain = Envelope <= _ceiling ? 1.0 : (_ceiling / Math.Max(1e-9, Envelope));
            double outVal = x * gain;
            if (outVal > _ceiling) return _ceiling;
            if (outVal < -_ceiling) return -_ceiling;
            return outVal;
        }
    }
}
