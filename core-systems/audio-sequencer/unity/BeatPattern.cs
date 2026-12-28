// Swarm Game Script Library | Audio Step Sequencer Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for StepSequencer.cs.

public class BeatPattern
{
    private readonly bool[] steps;
    private readonly float[] velocities;

    public BeatPattern(int length)
    {
        int n = length > 0 ? length : 16;
        steps = new bool[n];
        velocities = new float[n];
    }

    public void Toggle(int i, float velocity = 1f)
    {
        if (i >= 0 && i < steps.Length)
        {
            if (steps[i]) { steps[i] = false; velocities[i] = 0f; }
            else SetVelocity(i, velocity);
        }
    }

    public void SetVelocity(int i, float velocity)
    {
        if (i >= 0 && i < velocities.Length)
        {
            float clamped = velocity < 0f ? 0f : (velocity > 1f ? 1f : velocity);
            velocities[i] = clamped;
            steps[i] = clamped > 0f;
        }
    }

    public float GetVelocity(int i)
    {
        return (i >= 0 && i < velocities.Length) ? velocities[i] : 0f;
    }

    public bool IsActive(int i) { return i >= 0 && i < steps.Length && steps[i]; }
}
