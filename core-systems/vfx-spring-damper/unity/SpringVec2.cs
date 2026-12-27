// Swarm Game Script Library | Critical Spring Damper Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for SpringDamper.cs.

using UnityEngine;

public static class SpringVec2
{
    public static bool IsSettled(Vector2 pos, Vector2 target, float eps = 0.001f)
    {
        return Vector2.Distance(pos, target) <= eps;
    }
}
