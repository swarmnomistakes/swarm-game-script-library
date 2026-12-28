// Swarm Game Script Library | PID Controller Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call Update(setpoint, measurement, dt) each fixed tick. Call Reset() to restore the initial state.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class PidGains
    {
        public float Kp { get; set; }
        public float Ki { get; set; }
        public float Kd { get; set; }
        public float OutMin { get; set; }
        public float OutMax { get; set; }

        public PidGains(float kp = 1.0f, float ki = 0.0f, float kd = 0.0f, float outMin = -1.0f, float outMax = 1.0f)
        {
            Kp = Math.Max(0.0f, kp);
            Ki = Math.Max(0.0f, ki);
            Kd = Math.Max(0.0f, kd);
            OutMin = outMin;
            OutMax = Math.Max(outMin, outMax);
        }

        public float ClampOutput(float value)
        {
            if (value < OutMin) return OutMin;
            if (value > OutMax) return OutMax;
            return value;
        }
    }
}
