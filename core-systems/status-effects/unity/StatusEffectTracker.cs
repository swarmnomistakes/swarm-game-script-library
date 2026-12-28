// Swarm Game Script Library | Status Effect Stacker (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use StatusEffectTracker.cs alongside EffectDefinition.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System;
using System.Collections.Generic;
using UnityEngine;

public class StatusEffectTracker
{
    public struct TickEvent
    {
        public string EffectId;
        public float Amount;
        public int Stacks;
    }

    private readonly Dictionary<string, float> timers = new Dictionary<string, float>();
    private readonly Dictionary<string, int> stacks = new Dictionary<string, int>();
    private readonly Dictionary<string, float> tickAccums = new Dictionary<string, float>();
    private readonly Dictionary<string, EffectDefinition> definitions = new Dictionary<string, EffectDefinition>();
    private readonly Dictionary<string, Action<TickEvent>> callbacks = new Dictionary<string, Action<TickEvent>>();

    public void RegisterDefinition(EffectDefinition def)
    {
        if (def != null && !string.IsNullOrEmpty(def.id)) definitions[def.id] = def;
    }

    public void Apply(string id, float duration, int addStacks, int maxStacks)
    {
        Apply(id, duration, addStacks, maxStacks, null, null);
    }

    public void Apply(string id, float duration, int addStacks, int maxStacks, EffectDefinition def, Action<TickEvent> onTick)
    {
        if (def != null) definitions[id] = def;
        EffectDefinition resolved;
        int cap = definitions.TryGetValue(id, out resolved) ? resolved.maxStacks : maxStacks;
        float t = 0f;
        timers.TryGetValue(id, out t);
        timers[id] = Mathf.Max(t, duration);
        int s = 0;
        stacks.TryGetValue(id, out s);
        stacks[id] = Mathf.Min(cap, s + addStacks);
        if (!tickAccums.ContainsKey(id)) tickAccums[id] = 0f;
        if (onTick != null) callbacks[id] = onTick;
    }

    public List<TickEvent> Tick(float dt, Action<TickEvent> onTick = null)
    {
        List<TickEvent> events = new List<TickEvent>();
        List<string> keys = new List<string>(timers.Keys);
        for (int i = 0; i < keys.Count; i++)
        {
            string k = keys[i];
            float remaining = timers[k];
            float effDt = Mathf.Min(dt, Mathf.Max(0f, remaining));
            EffectDefinition def;
            if (definitions.TryGetValue(k, out def) && def.tickInterval > 0f)
            {
                float accum = tickAccums[k] + effDt;
                while (accum >= def.tickInterval - 1e-5f)
                {
                    accum -= def.tickInterval;
                    int curStacks = stacks[k];
                    TickEvent ev = new TickEvent { EffectId = k, Amount = def.valuePerTick * curStacks, Stacks = curStacks };
                    events.Add(ev);
                    Action<TickEvent> cb;
                    if (callbacks.TryGetValue(k, out cb) && cb != null) cb(ev);
                    if (onTick != null) onTick(ev);
                }
                tickAccums[k] = accum;
            }
            float nextTime = remaining - dt;
            if (nextTime <= 0f)
            {
                timers.Remove(k);
                stacks.Remove(k);
                tickAccums.Remove(k);
                callbacks.Remove(k);
            }
            else
            {
                timers[k] = nextTime;
            }
        }
        return events;
    }

    public int GetStacks(string id)
    {
        int s = 0;
        stacks.TryGetValue(id, out s);
        return s;
    }
}
