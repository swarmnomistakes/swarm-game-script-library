// Swarm Game Script Library | Kinematic Waypoint Follower (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Load 2D waypoints and call step(x, y, heading, speed, dt) to obtain updated pose and active target.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class WaypointFollower
    {
        private readonly List<float[]> _waypoints = new List<float[]>();
        private readonly float _arrivalRadius;
        private readonly float _maxTurnRate;
        private readonly string _mode;
        private int _direction = 1;

        public int Index { get; private set; }
        public bool Finished { get; private set; }

        public WaypointFollower(IEnumerable<float[]> waypoints, float arrivalRadius = 0.5f, float maxTurnRate = 3.0f, string mode = "loop")
        {
            if (waypoints != null) _waypoints.AddRange(waypoints);
            _arrivalRadius = Math.Max(0.01f, arrivalRadius);
            _maxTurnRate = Math.Max(0.01f, maxTurnRate);
            _mode = string.IsNullOrEmpty(mode) ? "loop" : mode;
        }

        private void Advance()
        {
            int n = _waypoints.Count;
            if (n <= 1) { Finished = true; return; }
            if (_mode == "loop") Index = (Index + 1) % n;
            else if (_mode == "ping_pong")
            {
                int nxt = Index + _direction;
                if (nxt >= n || nxt < 0) { _direction *= -1; nxt = Index + _direction; }
                Index = nxt;
            }
            else if (Index + 1 < n) Index += 1;
            else Finished = true;
        }

        public float[] Step(float x, float y, float heading, float speed, float dt)
        {
            if (_waypoints.Count == 0 || Finished || dt <= 0.0f) return new[] { x, y, heading };
            float[] t = _waypoints[Index];
            if (WaypointMath.Distance(x, y, t[0], t[1]) <= _arrivalRadius)
            {
                Advance();
                t = _waypoints[Index];
            }
            float desired = (float)Math.Atan2(t[1] - y, t[0] - x);
            float err = WaypointMath.SignedAngleError(heading, desired);
            float maxStep = _maxTurnRate * dt;
            float delta = Math.Max(-maxStep, Math.Min(maxStep, err));
            float newHeading = WaypointMath.WrapAngle(heading + delta);
            return new[] { x + (float)Math.Cos(newHeading) * speed * dt, y + (float)Math.Sin(newHeading) * speed * dt, newHeading };
        }
    }
}
