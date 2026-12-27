// Swarm Game Script Library | Camera Follow and Shake Rig (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use CameraFollow.cs alongside CameraShake.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class CameraFollow
{
    public static Vector2 Step(Vector2 current, Vector2 target, float dt, float smoothSpeed)
    {
        float t = 1f - Mathf.Exp(-Mathf.Max(0.01f, smoothSpeed) * dt);
        return Vector2.Lerp(current, target, t);
    }
}
