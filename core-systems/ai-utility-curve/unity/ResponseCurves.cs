// Swarm Game Script Library | Utility Curve Evaluator Helper (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register actions with RegisterAction(name, considerations), then call SelectBest(context) to rank decisions. Curve evaluation uses Evaluate(x, kind, slope, exponent, midpoint); the exponential curve is (exp(k * v) - 1) / (exp(k) - 1), with k equal to the greater of 0.01 and slope * 4 and v clamped to [0, 1]. Unknown curve names throw ArgumentException.
//   2. Zero external dependencies and zero network calls.

using System;

namespace SwarmGameScriptLibrary
{
    public static class ResponseCurves
    {
        public static double Clamp01(double x) { return Math.Max(0.0, Math.Min(1.0, x)); }

        public static double Evaluate(double x, string kind = "linear", double slope = 1.0, double exponent = 2.0, double midpoint = 0.5)
        {
            double v = Clamp01(x);
            if (kind == "linear") return Clamp01(v * slope);
            if (kind == "quadratic") return Clamp01(Math.Pow(v, Math.Max(0.1, exponent)));
            if (kind == "exponential")
            {
                double k = Math.Max(0.01, slope * 4.0);
                if (k > 100.0) return Clamp01(Math.Exp(k * (v - 1.0)) * (1.0 - Math.Exp(-k * v)) / (1.0 - Math.Exp(-k)));
                return Clamp01((Math.Exp(k * v) - 1.0) / (Math.Exp(k) - 1.0));
            }
            if (kind == "inverse") return 1.0 - v;
            if (kind == "logistic") return Clamp01(1.0 / (1.0 + Math.Exp(-(slope * 10.0) * (v - midpoint))));
            if (kind == "step") return v >= midpoint ? 1.0 : 0.0;
            throw new ArgumentException("Unknown response curve kind: " + kind);
        }

        public static double Compensate(double score, int count)
        {
            if (count <= 1 || score <= 0.0) return score;
            double mod = 1.0 - (1.0 / count);
            return score + (1.0 - score) * mod * score;
        }
    }
}
