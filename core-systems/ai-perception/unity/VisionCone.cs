// Swarm Game Script Library | AI Vision Cone and Threat Memory (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use VisionCone.cs alongside ThreatMemory.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class VisionCone
{
    public static bool CanSee(Vector2 origin, Vector2 forward, Vector2 target, float range, float halfAngleDeg)
    {
        Vector2 diff = target - origin;
        float dist = diff.magnitude;
        if (dist > range) return false;
        if (dist < 0.001f) return true;
        float cosTheta = Vector2.Dot(forward.normalized, diff / dist);
        return cosTheta >= Mathf.Cos(halfAngleDeg * Mathf.Deg2Rad);
    }
}
