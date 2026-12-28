// Swarm Game Script Library | Kinematic Waypoint Follower (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Load 2D waypoints, optionally configure a lookahead distance, and call Step(x, y, heading, speed, dt) to obtain the updated pose and active target. Call StepDetailed(x, y, heading, speed, dt) to also read the active target.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class WaypointFollower
    {
        public struct StepResult
        {
            public float X, Y, Heading, TargetX, TargetY;
            public int Index;
            public bool Finished;
        }

        private readonly List<float[]> _waypoints;
        public float ArrivalRadius { get; set; }
        public float MaxTurnRate { get; set; }
        public string Mode { get; set; }
        public float LookaheadDistance { get; set; }
        public int Index { get; private set; }
        public bool Finished { get; private set; }
        private int _direction = 1;

        public WaypointFollower(IEnumerable<float[]> waypoints, float arrivalRadius = 0.5f, float maxTurnRate = 3.0f, string mode = "loop", float lookaheadDistance = 0.0f)
        {
            _waypoints = waypoints != null ? new List<float[]>(waypoints) : new List<float[]>();
            ArrivalRadius = Math.Max(0.01f, arrivalRadius);
            MaxTurnRate = Math.Max(0.01f, maxTurnRate);
            Mode = (mode == "loop" || mode == "ping_pong" || mode == "once") ? mode : "loop";
            LookaheadDistance = Math.Max(0.0f, lookaheadDistance);
        }

        private void Advance()
        {
            int n = _waypoints.Count;
            if (n <= 1) { if (Mode == "once") Finished = true; return; }
            if (Mode == "loop") Index = (Index + 1) % n;
            else if (Mode == "once") { if (Index + 1 >= n) Finished = true; else Index++; }
            else
            {
                int nxt = Index + _direction;
                if (nxt >= n || nxt < 0) { _direction *= -1; nxt = Index + _direction; }
                Index = nxt;
            }
        }

        public float[] ComputeLookaheadTarget(float x, float y)
        {
            float tx = _waypoints[Index][0], ty = _waypoints[Index][1];
            if (LookaheadDistance <= 0f) return new float[] { tx, ty };
            float dist = (float)Math.Sqrt((tx - x) * (tx - x) + (ty - y) * (ty - y));
            if (dist >= LookaheadDistance) return new float[] { tx, ty };
            float rem = LookaheadDistance - dist;
            int curIdx = Index, curDir = _direction, n = _waypoints.Count;
            float ax = tx, ay = ty;
            for (int s = 0; s < n; s++)
            {
                int nxtIdx;
                if (Mode == "loop") nxtIdx = (curIdx + 1) % n;
                else if (Mode == "once") { if (curIdx + 1 >= n) return new float[] { ax, ay }; nxtIdx = curIdx + 1; }
                else { nxtIdx = curIdx + curDir; if (nxtIdx >= n || nxtIdx < 0) { curDir *= -1; nxtIdx = curIdx + curDir; } }
                float bx = _waypoints[nxtIdx][0], by = _waypoints[nxtIdx][1];
                float seg = (float)Math.Sqrt((bx - ax) * (bx - ax) + (by - ay) * (by - ay));
                if (seg >= rem && seg > 1e-6f)
                {
                    float t = rem / seg;
                    return new float[] { ax + (bx - ax) * t, ay + (by - ay) * t };
                }
                rem -= seg; ax = bx; ay = by; curIdx = nxtIdx;
            }
            return new float[] { ax, ay };
        }

        public float[] Step(float x, float y, float heading, float speed, float dt)
        {
            StepResult r = StepDetailed(x, y, heading, speed, dt);
            return new float[] { r.X, r.Y, r.Heading };
        }

        public StepResult StepDetailed(float x, float y, float heading, float speed, float dt)
        {
            if (_waypoints.Count == 0 || Finished)
                return new StepResult { X = x, Y = y, Heading = heading, TargetX = x, TargetY = y, Index = Index, Finished = true };
            float[] wp = _waypoints[Index];
            if (dt <= 0f)
                return new StepResult { X = x, Y = y, Heading = heading, TargetX = wp[0], TargetY = wp[1], Index = Index, Finished = Finished };
            float d = dt;
            if (WaypointMath.Distance(x, y, wp[0], wp[1]) <= ArrivalRadius)
            {
                Advance();
                if (Finished)
                    return new StepResult { X = x, Y = y, Heading = heading, TargetX = wp[0], TargetY = wp[1], Index = Index, Finished = true };
            }
            float[] target = ComputeLookaheadTarget(x, y);
            float desired = (float)Math.Atan2(target[1] - y, target[0] - x);
            float err = WaypointMath.SignedAngleError(heading, desired);
            float maxDelta = MaxTurnRate * d;
            float delta = Math.Max(-maxDelta, Math.Min(maxDelta, err));
            float nh = WaypointMath.WrapAngle(heading + delta);
            float nx = x + (float)Math.Cos(nh) * speed * d;
            float ny = y + (float)Math.Sin(nh) * speed * d;
            if (Mode == "once" && Index == _waypoints.Count - 1)
            {
                float[] f = _waypoints[Index];
                if (WaypointMath.Distance(nx, ny, f[0], f[1]) <= ArrivalRadius)
                    Finished = true;
                else
                {
                    float mx = nx - x, my = ny - y;
                    float length2 = mx * mx + my * my;
                    if (length2 > 0f)
                    {
                        float t = Math.Max(0f, Math.Min(1f, ((f[0] - x) * mx + (f[1] - y) * my) / length2));
                        float cx = x + mx * t, cy = y + my * t;
                        if (WaypointMath.Distance(cx, cy, f[0], f[1]) <= ArrivalRadius)
                        {
                            nx = cx; ny = cy; Finished = true;
                        }
                    }
                }
                if (Finished) target = new float[] { f[0], f[1] };
            }
            return new StepResult { X = nx, Y = ny, Heading = nh, TargetX = target[0], TargetY = target[1], Index = Index, Finished = Finished };
        }
    }
}
