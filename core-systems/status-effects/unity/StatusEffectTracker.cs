// Swarm Game Script Library | Status Effect Stacker (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use StatusEffectTracker.cs alongside EffectDefinition.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public class StatusEffectTracker
{
    private readonly Dictionary<string, float> timers = new Dictionary<string, float>();
    private readonly Dictionary<string, int> stacks = new Dictionary<string, int>();

    public void Apply(string id, float duration, int addStacks, int maxStacks)
    {
        float t = 0f;
        timers.TryGetValue(id, out t);
        timers[id] = Mathf.Max(t, duration);
        int s = 0;
        stacks.TryGetValue(id, out s);
        stacks[id] = Mathf.Min(maxStacks, s + addStacks);
    }

    public int GetStacks(string id) { int s = 0; stacks.TryGetValue(id, out s); return s; }
}
