// Swarm Game Script Library | AI Steering Forces (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use SteeringForces.cs alongside FlockSeparation.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class SteeringForces
{
    public static Vector2 Seek(Vector2 pos, Vector2 vel, Vector2 target, float maxSpeed)
    {
        return (target - pos).normalized * maxSpeed - vel;
    }

    public static Vector2 Flee(Vector2 pos, Vector2 vel, Vector2 threat, float maxSpeed)
    {
        return (pos - threat).normalized * maxSpeed - vel;
    }

    public static Vector2 Arrive(Vector2 pos, Vector2 vel, Vector2 target, float maxSpeed, float slowRadius)
    {
        Vector2 offset = target - pos;
        float dist = offset.magnitude;
        if (dist < 0.001f) return -vel;
        float speed = maxSpeed * Mathf.Min(1f, dist / Mathf.Max(0.001f, slowRadius));
        return (offset / dist) * speed - vel;
    }
}
