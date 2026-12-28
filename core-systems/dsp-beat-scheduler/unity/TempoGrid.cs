// Swarm Game Script Library | Beat Grid Scheduler Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register step events with Schedule(tick, label) and call Poll(currentTime, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class TempoGrid
    {
        public double Bpm { get; set; }
        public int Ppq { get; set; }
        public int BeatsPerBar { get; set; }
        public double Swing { get; set; }

        public TempoGrid(double bpm = 120.0, int ppq = 96, int beatsPerBar = 4, double swing = 0.0)
        {
            Bpm = Math.Max(20.0, Math.Min(400.0, bpm));
            Ppq = Math.Max(1, ppq);
            BeatsPerBar = Math.Max(1, beatsPerBar);
            Swing = Math.Max(0.0, Math.Min(0.5, swing));
        }

        public double SecondsPerTick() { return (60.0 / Bpm) / Ppq; }

        public double TickToSeconds(int tick)
        {
            double beatSec = 60.0 / Bpm;
            double beatIdx = Math.Floor((double)tick / Ppq);
            double frac = (tick - beatIdx * Ppq) / Ppq;
            double sw = Math.Max(0.0, Math.Min(0.5, Swing));
            double swungFrac = frac;
            if (sw > 0.0)
            {
                swungFrac = frac <= 0.5
                    ? frac * (1.0 + sw)
                    : 0.5 * (1.0 + sw) + (frac - 0.5) * (1.0 - sw);
            }
            return (beatIdx + swungFrac) * beatSec;
        }
    }
}
