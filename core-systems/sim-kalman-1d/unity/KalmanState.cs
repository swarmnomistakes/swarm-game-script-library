// Swarm Game Script Library | Kalman 1D Filter Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Initialize with process noise q and measurement noise r, then call Update(measurement) each sample step.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public sealed class KalmanState
    {
        public double Estimate { get; set; }
        public double ErrorCov { get; set; }
        public double LastGain { get; set; }
        public double LastInnovation { get; set; }

        public KalmanState(double estimate = 0.0, double errorCov = 1.0)
        {
            Estimate = estimate;
            ErrorCov = Math.Max(1e-9, errorCov);
        }

        public double NormalizedInnovation(double measurementVar)
        {
            return Math.Abs(LastInnovation) / Math.Sqrt(Math.Max(1e-9, ErrorCov + measurementVar));
        }
    }
}
