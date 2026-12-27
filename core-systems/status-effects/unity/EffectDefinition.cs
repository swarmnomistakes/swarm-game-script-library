// Swarm Game Script Library | Status Effect Stacker Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for StatusEffectTracker.cs.

public class EffectDefinition
{
    public string id;
    public int maxStacks = 5;
    public float tickInterval = 1f;
    public float valuePerTick = 5f;
}
