// Swarm Game Script Library | AI Steering Forces Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for SteeringForces.cs.

using System.Collections.Generic;
using UnityEngine;

public static class FlockSeparation
{
    public static Vector2 Compute(Vector2 pos, List<Vector2> neighbors, float minDist)
    {
        Vector2 push = Vector2.zero;
        int count = 0;
        for (int i = 0; i < neighbors.Count; i++)
        {
            Vector2 diff = pos - neighbors[i];
            float d = diff.magnitude;
            if (d > 0.001f && d < minDist)
            {
                push += diff / (d * d);
                count++;
            }
        }
        return count > 0 ? push / count : Vector2.zero;
    }
}
