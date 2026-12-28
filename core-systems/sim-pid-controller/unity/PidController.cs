// Swarm Game Script Library | PID Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Configure Kp, Ki, Kd gains, output limits, and optional setpoint ramping, then call Update(setpoint, measurement, dt) each fixed tick. Call Reset() to restore the initial state.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class PidController
    {
        private readonly PidGains _gains;
        private readonly float _integralLimit;
        private readonly float _derivativeAlpha;
        public float SetpointRampRate { get; set; }
        public float InitialSetpoint { get; set; }
        public float EffectiveSetpoint { get; private set; }
        private float _integral;
        private bool _hasPrev;
        private float _prevMeasurement;
        private float _filteredDerivative;
        public float LastOutput { get; private set; }

        public PidController(PidGains gains = null, float integralLimit = 10.0f, float derivativeAlpha = 0.25f, float setpointRampRate = 0.0f, float initialSetpoint = 0.0f)
        {
            _gains = gains ?? new PidGains();
            _integralLimit = Math.Max(0f, integralLimit);
            _derivativeAlpha = Math.Max(0f, Math.Min(1f, derivativeAlpha));
            SetpointRampRate = Math.Max(0f, setpointRampRate);
            InitialSetpoint = initialSetpoint;
            Reset();
        }

        public void Reset()
        {
            _integral = 0f;
            _hasPrev = false;
            _prevMeasurement = 0f;
            _filteredDerivative = 0f;
            EffectiveSetpoint = InitialSetpoint;
            LastOutput = 0f;
        }

        public float Update(float setpoint, float measurement, float dt)
        {
            if (dt <= 0.0f) return LastOutput;
            float d = dt;
            if (SetpointRampRate > 0f)
            {
                float maxStep = SetpointRampRate * d;
                float diff = setpoint - EffectiveSetpoint;
                EffectiveSetpoint = Math.Abs(diff) <= maxStep ? setpoint : EffectiveSetpoint + (diff > 0f ? maxStep : -maxStep);
            }
            else EffectiveSetpoint = setpoint;

            float err = EffectiveSetpoint - measurement;
            _integral = Math.Max(-_integralLimit, Math.Min(_integralLimit, _integral + err * d));
            float rawD = _hasPrev ? -(measurement - _prevMeasurement) / d : 0f;
            _prevMeasurement = measurement;
            _hasPrev = true;
            _filteredDerivative += _derivativeAlpha * (rawD - _filteredDerivative);
            LastOutput = _gains.ClampOutput(_gains.Kp * err + _gains.Ki * _integral + _gains.Kd * _filteredDerivative);
            return LastOutput;
        }
    }
}
