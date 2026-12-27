// Swarm Game Script Library | Beat Grid Scheduler Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register step events by tick offset and call poll(current_time, lookahead) each frame or audio block.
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
            double baseTime = tick * SecondsPerTick();
            double halfBeat = Ppq * 0.5;
            if (Swing > 0.0 && Math.Abs((tick % Ppq) - halfBeat) < 1e-6)
            {
                baseTime += Swing * halfBeat * SecondsPerTick();
            }
            return baseTime;
        }
    }
}
