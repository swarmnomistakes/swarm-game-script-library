// Swarm Game Script Library | PID Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure Kp, Ki, Kd gains and output limits, then call update(setpoint, measurement, dt) each fixed tick.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class PidController
    {
        private readonly PidGains _gains;
        private readonly float _integralLimit;
        private readonly float _derivativeAlpha;
        private float _integral;
        private bool _hasPrev;
        private float _prevMeasurement;
        private float _filteredD;

        public float LastOutput { get; private set; }

        public PidController(PidGains gains = null, float integralLimit = 10.0f, float derivativeAlpha = 0.25f)
        {
            _gains = gains ?? new PidGains();
            _integralLimit = Math.Max(0.0f, integralLimit);
            _derivativeAlpha = Math.Max(0.0f, Math.Min(1.0f, derivativeAlpha));
        }

        public void Reset()
        {
            _integral = 0.0f;
            _hasPrev = false;
            _prevMeasurement = 0.0f;
            _filteredD = 0.0f;
            LastOutput = 0.0f;
        }

        public float Update(float setpoint, float measurement, float dt)
        {
            if (dt <= 0.0f) return LastOutput;
            float err = setpoint - measurement;
            _integral = Math.Max(-_integralLimit, Math.Min(_integralLimit, _integral + err * dt));
            float rawD = _hasPrev ? -(measurement - _prevMeasurement) / dt : 0.0f;
            _prevMeasurement = measurement;
            _hasPrev = true;
            _filteredD = (1.0f - _derivativeAlpha) * _filteredD + _derivativeAlpha * rawD;
            float raw = _gains.Kp * err + _gains.Ki * _integral + _gains.Kd * _filteredD;
            LastOutput = _gains.ClampOutput(raw);
            return LastOutput;
        }
    }
}
