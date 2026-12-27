// Swarm Game Script Library | Lap and Checkpoint Tracker (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach LapCheckpointTracker to a RaceManager GameObject.
//   2. Call PassCheckpoint(index) from checkpoint trigger colliders.

using System;
using UnityEngine;

public class LapCheckpointTracker : MonoBehaviour
{
    [SerializeField] private int totalCheckpoints = 4;
    [SerializeField] private int totalLaps = 3;

    public event Action<int, float> OnLapCompleted;
    public event Action<float, float> OnRaceFinished;

    private int currentLap = 1;
    private int nextCheckpoint = 0;
    private float totalTime = 0f;
    private float lapTime = 0f;
    private float bestLap = float.MaxValue;
    private bool finished = false;

    private void Update()
    {
        if (finished) return;
        totalTime += Time.deltaTime;
        lapTime += Time.deltaTime;
    }

    public bool PassCheckpoint(int index)
    {
        if (finished || index != nextCheckpoint) return false;
        nextCheckpoint += 1;
        if (nextCheckpoint >= totalCheckpoints)
        {
            nextCheckpoint = 0;
            if (lapTime < bestLap) bestLap = lapTime;
            if (OnLapCompleted != null) OnLapCompleted(currentLap, lapTime);
            lapTime = 0f;
            if (currentLap >= totalLaps) { finished = true; if (OnRaceFinished != null) OnRaceFinished(totalTime, bestLap); }
            else currentLap += 1;
        }
        return true;
    }
}
