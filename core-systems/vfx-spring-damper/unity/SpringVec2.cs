// Swarm Game Script Library | Critical Spring Damper Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for SpringDamper.cs.

using UnityEngine;

public static class SpringVec2
{
    public static (Vector2 Pos, Vector2 Vel) StepVec2(Vector2 pos, Vector2 target, Vector2 vel, float smoothTime, float dt)
    {
        var sx = SpringDamper.Step(pos.x, target.x, vel.x, smoothTime, dt);
        var sy = SpringDamper.Step(pos.y, target.y, vel.y, smoothTime, dt);
        return (new Vector2(sx.Value, sy.Value), new Vector2(sx.Velocity, sy.Velocity));
    }

    public static bool IsSettled(Vector2 pos, Vector2 target, float eps = 0.001f)
    {
        return Vector2.Distance(pos, target) <= eps;
    }

    public static bool IsSettled(Vector2 pos, Vector2 target, Vector2 vel, float eps = 0.001f, float velEps = 0.01f)
    {
        return Vector2.Distance(pos, target) <= eps && vel.magnitude <= velEps;
    }
}
