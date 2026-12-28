// Swarm Game Script Library | Kinematic Waypoint Follower Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Load 2D waypoints, optionally configure a lookahead distance, and call Step(x, y, heading, speed, dt) to obtain the updated pose and active target. Call StepDetailed(x, y, heading, speed, dt) to also read the active target.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class WaypointMath
    {
        public static float WrapAngle(float rad)
        {
            const float TwoPi = (float)(Math.PI * 2.0);
            while (rad > Math.PI) rad -= TwoPi;
            while (rad < -Math.PI) rad += TwoPi;
            return rad;
        }

        public static float SignedAngleError(float currentHeading, float targetHeading)
        {
            return WrapAngle(targetHeading - currentHeading);
        }

        public static float Distance(float ax, float ay, float bx, float by)
        {
            float dx = bx - ax;
            float dy = by - ay;
            return (float)Math.Sqrt(dx * dx + dy * dy);
        }
    }
}
