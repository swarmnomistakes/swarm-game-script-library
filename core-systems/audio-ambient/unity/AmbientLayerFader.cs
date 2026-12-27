// Swarm Game Script Library | Ambient Audio Crossfade Params (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use AmbientLayerFader.cs alongside LfoModulator.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public class AmbientLayerFader
{
    private readonly Dictionary<string, float> weights = new Dictionary<string, float>();

    public float FadeToward(string layerId, float target, float dt, float rate)
    {
        float cur = 0f;
        weights.TryGetValue(layerId, out cur);
        cur = Mathf.MoveTowards(cur, Mathf.Clamp01(target), rate * dt);
        weights[layerId] = cur;
        return cur;
    }
}
