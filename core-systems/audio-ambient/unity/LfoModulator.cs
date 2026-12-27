// Swarm Game Script Library | Ambient Audio Crossfade Params Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for AmbientLayerFader.cs.

using UnityEngine;

public class LfoModulator
{
    public float freqHz = 0.25f;
    private float phase = 0f;

    public float Tick(float dt, float depth)
    {
        phase = (phase + freqHz * dt) % 1f;
        return Mathf.Sin(phase * Mathf.PI * 2f) * depth;
    }
}
