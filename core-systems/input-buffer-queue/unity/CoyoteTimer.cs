// Swarm Game Script Library | Coyote and Input Buffer Queue Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call Push(action) on press, Update(dt, grounded) each tick, and Consume(action) when your state allows execution.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class CoyoteTimer
    {
        public double Duration { get; set; }
        public double Remaining { get; private set; }

        public CoyoteTimer(double duration = 0.12) { Duration = Math.Max(0.0, duration); }

        public void Update(double dt, bool grounded)
        {
            Remaining = grounded ? Duration : Math.Max(0.0, Remaining - Math.Max(0.0, dt));
        }

        public bool IsActive { get { return Remaining > 0.0; } }

        public bool Consume()
        {
            if (Remaining > 0.0) { Remaining = 0.0; return true; }
            return false;
        }
    }
}
