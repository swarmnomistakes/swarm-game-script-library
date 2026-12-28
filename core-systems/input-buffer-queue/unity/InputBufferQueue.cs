// Swarm Game Script Library | Coyote and Input Buffer Queue (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Call Push(action) on press, Update(dt, grounded) each tick, and Consume(action) when your state allows execution.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class InputBufferQueue
    {
        private readonly double _bufferWindow;
        private readonly CoyoteTimer _coyote;
        private readonly Dictionary<string, double> _buffered = new Dictionary<string, double>();

        public InputBufferQueue(double bufferWindow = 0.15, double coyoteWindow = 0.12)
        {
            _bufferWindow = Math.Max(0.0, bufferWindow);
            _coyote = new CoyoteTimer(coyoteWindow);
        }

        public void Push(string action) { _buffered[action] = _bufferWindow; }

        public void Update(double dt, bool grounded)
        {
            _coyote.Update(dt, grounded);
            var expired = new List<string>();
            var keys = new List<string>(_buffered.Keys);
            for (int i = 0; i < keys.Count; i++)
            {
                string k = keys[i];
                _buffered[k] -= Math.Max(0.0, dt);
                if (_buffered[k] <= 0.0) expired.Add(k);
            }
            for (int i = 0; i < expired.Count; i++) _buffered.Remove(expired[i]);
        }

        public bool Consume(string action) { return _buffered.Remove(action); }

        public bool TryCoyoteJump(string action = "jump")
        {
            if (_coyote.IsActive && Consume(action)) { _coyote.Consume(); return true; }
            return false;
        }
    }
}
