// Swarm Game Script Library | Kalman 1D Filter (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Initialize with process noise q and measurement noise r, then call Update(measurement) each sample step.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class Kalman1D
    {
        public double ProcessVar { get; set; }
        public double MeasurementVar { get; set; }
        public KalmanState State { get; private set; }

        public Kalman1D(double processVar = 0.01, double measurementVar = 0.25, double initialEstimate = 0.0, double initialCov = 1.0)
        {
            ProcessVar = Math.Max(1e-9, processVar);
            MeasurementVar = Math.Max(1e-9, measurementVar);
            State = new KalmanState(initialEstimate, initialCov);
        }

        public double Predict(double controlDelta = 0.0)
        {
            State.Estimate += controlDelta;
            State.ErrorCov += ProcessVar;
            return State.Estimate;
        }

        public double Update(double measurement, double controlDelta = 0.0)
        {
            Predict(controlDelta);
            double innovation = measurement - State.Estimate;
            double gain = State.ErrorCov / (State.ErrorCov + MeasurementVar);
            State.Estimate += gain * innovation;
            State.ErrorCov = Math.Max(1e-9, (1.0 - gain) * State.ErrorCov);
            State.LastGain = gain;
            State.LastInnovation = innovation;
            return State.Estimate;
        }
    }
}
