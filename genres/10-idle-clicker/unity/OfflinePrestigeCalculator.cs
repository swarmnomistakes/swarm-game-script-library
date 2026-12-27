// Swarm Game Script Library | Offline Progress and Prestige Calculator (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach OfflinePrestigeCalculator alongside ClickerEconomy.
//   2. Call ComputeOfflineGain() on save load and ComputePrestigePoints() for prestige resets.

using System;
using UnityEngine;

public class OfflinePrestigeCalculator : MonoBehaviour
{
    [SerializeField] private double maxOfflineSeconds = 28800.0;
    [SerializeField] private double offlineEfficiency = 0.75;
    [SerializeField] private double prestigeThreshold = 10000.0;
    [SerializeField] private double bonusPerPoint = 0.1;

    public double ComputeOfflineGain(long lastUnixSeconds, long nowUnixSeconds, double incomePerSec)
    {
        double elapsed = Math.Max(0.0, Math.Min(maxOfflineSeconds, (double)(nowUnixSeconds - lastUnixSeconds)));
        return elapsed * Math.Max(0.0, incomePerSec) * Math.Max(0.0, Math.Min(1.0, offlineEfficiency));
    }

    public int ComputePrestigePoints(double lifetimeEarned)
    {
        return lifetimeEarned < prestigeThreshold ? 0 : (int)Math.Floor(Math.Sqrt(lifetimeEarned / prestigeThreshold));
    }

    public double MultiplierForPoints(int totalPoints) { return 1.0 + Math.Max(0, totalPoints) * bonusPerPoint; }
}
