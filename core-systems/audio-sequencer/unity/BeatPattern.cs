// Swarm Game Script Library | Audio Step Sequencer Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for StepSequencer.cs.

public class BeatPattern
{
    private bool[] steps;
    public BeatPattern(int length) { steps = new bool[length > 0 ? length : 16]; }
    public void Toggle(int i) { if (i >= 0 && i < steps.Length) steps[i] = !steps[i]; }
    public bool IsActive(int i) { return i >= 0 && i < steps.Length && steps[i]; }
}
