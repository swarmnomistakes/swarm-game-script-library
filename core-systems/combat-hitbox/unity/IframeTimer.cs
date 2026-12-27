// Swarm Game Script Library | Combat Damage and I-Frames Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for DamageCalculator.cs.

using UnityEngine;

public class IframeTimer
{
    public float Remaining { get; private set; }
    public void Trigger(float sec) { Remaining = Mathf.Max(Remaining, sec); }
    public void Tick(float dt) { Remaining = Mathf.Max(0f, Remaining - dt); }
    public bool IsInvulnerable() { return Remaining > 0f; }
}
