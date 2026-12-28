// Swarm Game Script Library | Audio Mixer Bus and Ducking (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use MixerDucking.cs alongside DbConverter.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public class MixerDucking
{
    public float CurrentGain { get; private set; }
    private float targetGain = 1f;
    public float speed = 6f;

    public MixerDucking() { CurrentGain = 1f; }
    public void SetDucked(bool ducked, float duckLevel) { targetGain = ducked ? duckLevel : 1f; }
    public void ProcessSidechain(float inputLevel, float threshold = 0.25f, float duckLevel = 0.35f)
    {
        SetDucked(inputLevel >= threshold, duckLevel);
    }
    public float Tick(float dt) { CurrentGain = Mathf.MoveTowards(CurrentGain, targetGain, speed * dt); return CurrentGain; }
}
