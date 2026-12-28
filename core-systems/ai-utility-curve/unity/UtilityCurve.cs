// Swarm Game Script Library | Utility Curve Evaluator (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Register actions with RegisterAction(name, considerations), then call SelectBest(context) to rank decisions. Curve evaluation uses Evaluate(x, kind, slope, exponent, midpoint); the exponential curve is (exp(k * v) - 1) / (exp(k) - 1), with k equal to the greater of 0.01 and slope * 4 and v clamped to [0, 1]. Unknown curve names throw ArgumentException.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class UtilityCurve
    {
        public sealed class Consideration
        {
            public string Key;
            public string Kind = "linear";
            public double Slope = 1.0;
            public double Exponent = 2.0;
            public double Midpoint = 0.5;
        }

        private readonly Dictionary<string, List<Consideration>> _actions = new Dictionary<string, List<Consideration>>();

        public void RegisterAction(string name, List<Consideration> considerations)
        {
            _actions[name] = considerations ?? new List<Consideration>();
        }

        public double ScoreAction(string name, Dictionary<string, double> context)
        {
            List<Consideration> list;
            if (!_actions.TryGetValue(name, out list) || list.Count == 0) return 0.0;
            double prod = 1.0;
            for (int i = 0; i < list.Count; i++)
            {
                Consideration c = list[i];
                double raw = 0.0;
                context.TryGetValue(c.Key, out raw);
                prod *= ResponseCurves.Evaluate(raw, c.Kind, c.Slope, c.Exponent, c.Midpoint);
                if (prod <= 0.0) return 0.0;
            }
            return ResponseCurves.Compensate(prod, list.Count);
        }

        public KeyValuePair<string, double> SelectBest(Dictionary<string, double> context)
        {
            var names = new List<string>(_actions.Keys);
            names.Sort(StringComparer.Ordinal);
            string bestName = null;
            double bestScore = -1.0;
            for (int i = 0; i < names.Count; i++)
            {
                double score = ScoreAction(names[i], context);
                if (score > bestScore)
                {
                    bestScore = score;
                    bestName = names[i];
                }
            }
            return new KeyValuePair<string, double>(bestName, Math.Max(0.0, bestScore));
        }
    }
}
