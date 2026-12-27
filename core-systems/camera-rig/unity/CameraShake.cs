// Swarm Game Script Library | Camera Follow and Shake Rig Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for CameraFollow.cs.

using UnityEngine;

public class CameraShake
{
    public float trauma = 0f;
    public float decay = 1.6f;
    public float maxOffset = 0.4f;

    public void AddTrauma(float amount) { trauma = Mathf.Clamp01(trauma + amount); }
    public Vector2 Tick(float dt)
    {
        trauma = Mathf.Max(0f, trauma - decay * dt);
        float p = trauma * trauma;
        return new Vector2(Random.Range(-1f, 1f), Random.Range(-1f, 1f)) * maxOffset * p;
    }
}
