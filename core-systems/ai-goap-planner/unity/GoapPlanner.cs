// Swarm Game Script Library | GOAP Mini Planner (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Define actions with AddAction(name, cost, preconditions, effects), then call Plan(startState, goalState) to retrieve the lowest-cost plan or PlanWithStatus(startState, goalState) to also read the planning status.
//   2. Zero external dependencies and zero network calls.

using System;
using System.Collections.Generic;

namespace SwarmGameScriptLibrary
{
    public enum GoapPlanStatus { Ok, AlreadySatisfied, NoPlan, NodeLimit }

    public sealed class GoapPlanResult
    {
        public GoapPlanStatus Status { get; set; }
        public List<string> Plan { get; set; }
        public double Cost { get; set; }
    }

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
            public double G;
            public double F = 0.0;
            public int Order;
            public Dictionary<string, bool> State;
            public List<string> Path;
        }

        private readonly List<ActionDef> _actions = new List<ActionDef>();
        private readonly int _maxNodes;
        public GoapPlanStatus LastStatus { get; private set; } = GoapPlanStatus.NoPlan;

        public GoapPlanner(int maxNodes = 256) { _maxNodes = Math.Max(1, maxNodes); }

        public void AddAction(ActionDef action) { if (action != null) _actions.Add(action); }

        public void AddAction(string name, double cost, Dictionary<string, bool> preconditions, Dictionary<string, bool> effects)
        {
            _actions.Add(new ActionDef
            {
                Name = name,
                Cost = Math.Max(0.01, cost),
                Preconditions = new Dictionary<string, bool>(preconditions),
                Effects = new Dictionary<string, bool>(effects)
            });
        }

        public GoapPlanResult PlanWithStatus(Dictionary<string, bool> startState, Dictionary<string, bool> goalState)
        {
            if (GoapWorldState.Matches(startState, goalState))
            {
                LastStatus = GoapPlanStatus.AlreadySatisfied;
                return new GoapPlanResult { Status = GoapPlanStatus.AlreadySatisfied, Plan = new List<string>(), Cost = 0.0 };
            }
            var open = new List<Node> { new Node { G = 0.0, Order = 0, State = new Dictionary<string, bool>(startState), Path = new List<string>() } };
            var bestCost = new Dictionary<string, double> { { GoapWorldState.Key(startState), 0.0 } };
            int counter = 0;
            int expanded = 0;
            while (open.Count > 0)
            {
                int bestIdx = 0;
                for (int i = 1; i < open.Count; i++)
                {
                    if (open[i].G < open[bestIdx].G || (open[i].G == open[bestIdx].G && open[i].Order < open[bestIdx].Order))
                        bestIdx = i;
                }
                Node cur = open[bestIdx];
                open.RemoveAt(bestIdx);
                string skey = GoapWorldState.Key(cur.State);
                if (cur.G > bestCost[skey] + 1e-12) continue;
                if (GoapWorldState.Matches(cur.State, goalState))
                {
                    LastStatus = GoapPlanStatus.Ok;
                    return new GoapPlanResult { Status = GoapPlanStatus.Ok, Plan = new List<string>(cur.Path), Cost = cur.G };
                }
                expanded++;
                if (expanded > _maxNodes)
                {
                    LastStatus = GoapPlanStatus.NodeLimit;
                    return new GoapPlanResult { Status = GoapPlanStatus.NodeLimit, Plan = new List<string>(), Cost = 0.0 };
                }
                for (int a = 0; a < _actions.Count; a++)
                {
                    ActionDef act = _actions[a];
                    if (act.Preconditions != null && !GoapWorldState.Matches(cur.State, act.Preconditions)) continue;
                    var nxt = GoapWorldState.ApplyEffects(cur.State, act.Effects ?? new Dictionary<string, bool>());
                    string nkey = GoapWorldState.Key(nxt);
                    double ng = cur.G + Math.Max(0.01, act.Cost);
                    double existing;
                    if (!bestCost.TryGetValue(nkey, out existing) || ng + 1e-12 < existing)
                    {
                        bestCost[nkey] = ng;
                        counter++;
                        var nextPath = new List<string>(cur.Path) { act.Name };
                        open.Add(new Node { G = ng, Order = counter, State = nxt, Path = nextPath });
                    }
                }
            }
            LastStatus = GoapPlanStatus.NoPlan;
            return new GoapPlanResult { Status = GoapPlanStatus.NoPlan, Plan = new List<string>(), Cost = 0.0 };
        }

        public List<string> Plan(Dictionary<string, bool> startState, Dictionary<string, bool> goalState)
        {
            return PlanWithStatus(startState, goalState).Plan;
        }
    }
}
