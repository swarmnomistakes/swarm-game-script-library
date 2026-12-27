// Swarm Game Script Library | GOAP Mini Planner (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with preconditions, effects, and cost, then call plan(start_state, goal_state) to retrieve an ordered plan.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public sealed class GoapPlanner
    {
        public sealed class ActionDef
        {
            public string Name;
            public double Cost;
            public Dictionary<string, bool> Preconditions = new Dictionary<string, bool>();
            public Dictionary<string, bool> Effects = new Dictionary<string, bool>();
        }

        private sealed class Node
        {
            public double F;
            public double G;
            public Dictionary<string, bool> State;
            public List<string> Path;
        }

        private readonly List<ActionDef> _actions = new List<ActionDef>();
        private readonly int _maxNodes;

        public GoapPlanner(int maxNodes = 256) { _maxNodes = Math.Max(1, maxNodes); }
        public void AddAction(ActionDef action) { if (action != null) _actions.Add(action); }

        public List<string> Plan(Dictionary<string, bool> startState, Dictionary<string, bool> goalState)
        {
            var open = new List<Node> { new Node { F = GoapWorldState.MismatchCount(startState, goalState), G = 0.0, State = new Dictionary<string, bool>(startState), Path = new List<string>() } };
            int visited = 0;
            while (open.Count > 0 && visited < _maxNodes)
            {
                open.Sort((a, b) => a.F.CompareTo(b.F));
                Node cur = open[0];
                open.RemoveAt(0);
                visited++;
                if (GoapWorldState.Matches(cur.State, goalState)) return cur.Path;
                for (int i = 0; i < _actions.Count; i++)
                {
                    ActionDef act = _actions[i];
                    if (!GoapWorldState.Matches(cur.State, act.Preconditions)) continue;
                    var nxt = GoapWorldState.ApplyEffects(cur.State, act.Effects);
                    double ng = cur.G + Math.Max(0.01, act.Cost);
                    var np = new List<string>(cur.Path) { act.Name };
                    open.Add(new Node { F = ng + GoapWorldState.MismatchCount(nxt, goalState), G = ng, State = nxt, Path = np });
                }
            }
            return new List<string>();
        }
    }
}
