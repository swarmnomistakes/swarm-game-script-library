// Swarm Game Script Library | Procedural SFX Envelope and Osc (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use AdsrEnvelope.cs alongside OscillatorMath.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class AdsrEnvelope
{
    public static float Evaluate(float t, float duration, float attack, float decay, float sustain, float release)
    {
        if (t < 0f || t > duration + release) return 0f;
        if (t < attack) return t / Mathf.Max(0.0001f, attack);
        if (t < attack + decay) return Mathf.Lerp(1f, sustain, (t - attack) / Mathf.Max(0.0001f, decay));
        if (t <= duration) return sustain;
        return Mathf.Lerp(sustain, 0f, (t - duration) / Mathf.Max(0.0001f, release));
    }
}
