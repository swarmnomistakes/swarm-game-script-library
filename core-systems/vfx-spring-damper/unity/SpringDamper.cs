// Swarm Game Script Library | Critical Spring Damper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use SpringDamper.cs alongside SpringVec2.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using UnityEngine;

public static class SpringDamper
{
    public static (float Value, float Velocity) Step(float current, float target, float velocity, float smoothTime, float dt)
    {
        float st = Mathf.Max(0.0001f, smoothTime);
        float omega = 2f / st;
        float x = omega * dt;
        float expTerm = 1f / (1f + x + 0.48f * x * x + 0.235f * x * x * x);
        float change = current - target;
        float temp = (velocity + omega * change) * dt;
        float newVel = (velocity - omega * temp) * expTerm;
        float newVal = target + (change + temp) * expTerm;
        return (newVal, newVel);
    }
}
