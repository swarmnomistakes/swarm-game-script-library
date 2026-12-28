// Swarm Game Script Library | Client Prediction Ring Buffer (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use PredictionBuffer.cs alongside ReconcileHelper.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System;
using System.Collections.Generic;
using UnityEngine;

public class PredictionBuffer<TInput, TState>
{
    public readonly int MaxHistory;
    private readonly Dictionary<int, (TInput Input, TState State)> _entries = new Dictionary<int, (TInput, TState)>();

    public PredictionBuffer(int maxHistory = 120)
    {
        MaxHistory = Mathf.Max(8, maxHistory);
    }

    public void Record(int tick, TInput input, TState state)
    {
        _entries[tick] = (input, state);
        int cutoff = tick - MaxHistory;
        var stale = new List<int>();
        foreach (int k in _entries.Keys)
        {
            if (k < cutoff) stale.Add(k);
        }
        for (int i = 0; i < stale.Count; i++) _entries.Remove(stale[i]);
    }

    public bool TryGet(int tick, out TInput input, out TState state)
    {
        if (_entries.TryGetValue(tick, out var entry))
        {
            input = entry.Input;
            state = entry.State;
            return true;
        }
        input = default(TInput);
        state = default(TState);
        return false;
    }

    public List<(int Tick, TInput Input)> PendingAfter(int ackTick)
    {
        var ticks = new List<int>();
        foreach (int k in _entries.Keys)
        {
            if (k > ackTick) ticks.Add(k);
        }
        ticks.Sort();
        var pending = new List<(int, TInput)>();
        for (int i = 0; i < ticks.Count; i++)
        {
            int t = ticks[i];
            pending.Add((t, _entries[t].Input));
        }
        return pending;
    }

    public TState Reconcile(int ackTick, TState authoritativeState, Func<TState, TInput, TState> simulateStep)
    {
        var acknowledged = new List<int>();
        foreach (int k in _entries.Keys)
        {
            if (k <= ackTick) acknowledged.Add(k);
        }
        for (int i = 0; i < acknowledged.Count; i++) _entries.Remove(acknowledged[i]);
        var pending = PendingAfter(ackTick);
        TState state = authoritativeState;
        for (int i = 0; i < pending.Count; i++)
        {
            state = simulateStep(state, pending[i].Input);
            _entries[pending[i].Tick] = (pending[i].Input, state);
        }
        return state;
    }
}
