// Swarm Game Script Library | ADSR Envelope Generator (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call Trigger() on note-on, GateOff() on note-off, and Step() once per audio sample to obtain gain in [0, 1].
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class DspAdsrEnvelope
    {
        public double SampleRate { get; set; }
        public double Attack { get; set; }
        public double Decay { get; set; }
        public double Sustain { get; set; }
        public double Release { get; set; }
        public string Stage { get; private set; } = "idle";
        public double Value { get; private set; }

        public DspAdsrEnvelope(double sampleRate = 44100.0, double attack = 0.01, double decay = 0.1, double sustain = 0.7, double release = 0.2)
        {
            SampleRate = Math.Max(1.0, sampleRate);
            Attack = Math.Max(0.0005, attack);
            Decay = Math.Max(0.0005, decay);
            Sustain = Math.Max(0.0, Math.Min(1.0, sustain));
            Release = Math.Max(0.0005, release);
        }

        public void Trigger() { Stage = "attack"; }
        public void GateOff() { if (Stage != "idle") Stage = "release"; }

        public double Step()
        {
            if (Stage == "idle") Value = 0.0;
            else if (Stage == "attack")
            {
                Value += 1.0 / Math.Max(1.0, Attack * SampleRate);
                if (Value >= 1.0) { Value = 1.0; Stage = "decay"; }
            }
            else if (Stage == "decay")
            {
                Value -= (1.0 - Sustain) / Math.Max(1.0, Decay * SampleRate);
                if (Value <= Sustain) { Value = Sustain; Stage = "sustain"; }
            }
            else if (Stage == "sustain") Value = Sustain;
            else if (Stage == "release")
            {
                Value -= 1.0 / Math.Max(1.0, Release * SampleRate);
                if (Value <= 0.0) { Value = 0.0; Stage = "idle"; }
            }
            return Value;
        }
    }
}
