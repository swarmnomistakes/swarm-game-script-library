// Swarm Game Script Library | Client Prediction Ring Buffer Helper (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Companion module for PredictionBuffer.cs.

using UnityEngine;

public static class ReconcileHelper
{
    public static bool NeedsCorrection(Vector2 predicted, Vector2 authoritative, float tolerance = 0.05f)
    {
        return Vector2.Distance(predicted, authoritative) > tolerance;
    }
}
