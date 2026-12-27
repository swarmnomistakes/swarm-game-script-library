// Swarm Game Script Library | Audio Step Sequencer (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use StepSequencer.cs alongside BeatPattern.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;

public class StepSequencer
{
    public float bpm = 120f;
    public int totalSteps = 16;
    public int CurrentStep { get; private set; }
    private float accum = 0f;

    public float StepDuration() { return 60f / (bpm > 1f ? bpm : 1f) / 4f; }

    public List<int> Tick(float deltaTime)
    {
        List<int> fired = new List<int>();
        accum += deltaTime;
        float dur = StepDuration();
        while (accum >= dur)
        {
            accum -= dur;
            fired.Add(CurrentStep);
            CurrentStep = (CurrentStep + 1) % (totalSteps > 0 ? totalSteps : 1);
        }
        return fired;
    }
}
