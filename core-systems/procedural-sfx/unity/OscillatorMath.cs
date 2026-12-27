// Swarm Game Script Library | Procedural SFX Envelope and Osc Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for AdsrEnvelope.cs.

using UnityEngine;

public static class OscillatorMath
{
    public static float SampleWave(string kind, float phase)
    {
        float p = phase - Mathf.Floor(phase);
        if (kind == "square") return p < 0.5f ? 1f : -1f;
        if (kind == "saw") return 2f * p - 1f;
        if (kind == "triangle") return 4f * Mathf.Abs(p - 0.5f) - 1f;
        return Mathf.Sin(p * Mathf.PI * 2f);
    }
}
