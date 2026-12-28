// Swarm Game Script Library | Beat Grid Scheduler (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register step events with Schedule(tick, label) and call Poll(currentTime, lookahead) each frame or audio block. Swing continuously remaps time within each beat while preserving whole-beat times.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class BeatScheduler
    {
        private sealed class ScheduledEvent
        {
            public int Tick;
            public double Time;
            public string Label;
            public bool Fired;
        }

        private readonly TempoGrid _grid;
        private readonly List<ScheduledEvent> _events = new List<ScheduledEvent>();

        public BeatScheduler(double bpm = 120.0, int ppq = 96, int beatsPerBar = 4, double swing = 0.0)
        {
            _grid = new TempoGrid(bpm, ppq, beatsPerBar, swing);
        }

        public void Schedule(int tick, string label)
        {
            int t = Math.Max(0, tick);
            var ev = new ScheduledEvent { Tick = t, Time = _grid.TickToSeconds(t), Label = label ?? string.Empty };
            int at = _events.Count;
            while (at > 0 && _events[at - 1].Time > ev.Time) at--;
            _events.Insert(at, ev);
        }

        public List<string> Poll(double currentTime, double lookahead = 0.05)
        {
            double endTime = currentTime + Math.Max(0.0, lookahead);
            var due = new List<string>();
            for (int i = 0; i < _events.Count; i++)
            {
                if (!_events[i].Fired && _events[i].Time <= endTime)
                {
                    _events[i].Fired = true;
                    due.Add(_events[i].Label);
                }
            }
            return due;
        }
    }
}
