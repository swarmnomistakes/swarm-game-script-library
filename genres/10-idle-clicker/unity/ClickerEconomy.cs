// Swarm Game Script Library | Idle Clicker Economy (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach ClickerEconomy to a GameManager GameObject.
//   2. Call Click(), AddGenerator(), and BuyGenerator() from UI buttons. No Input System required.

using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class GeneratorEntry
{
    public string id;
    public double baseCost = 15.0;
    public double ratePerSec = 1.0;
    public double growthFactor = 1.15;
    public int count = 0;
    public double CurrentCost { get { return baseCost * Math.Pow(growthFactor, count); } }
}

public class ClickerEconomy : MonoBehaviour
{
    [SerializeField] private double clickPower = 1.0;
    [SerializeField] private double prestigeMultiplier = 1.0;

    private readonly Dictionary<string, GeneratorEntry> generators = new Dictionary<string, GeneratorEntry>();
    public double Currency { get; private set; }
    public double LifetimeEarned { get; private set; }
    public event Action<double, double> OnCurrencyChanged;

    public void AddGenerator(string id, double baseCost, double rate, double growth = 1.15)
    {
        GeneratorEntry g = new GeneratorEntry();
        g.id = id; g.baseCost = Math.Max(1.0, baseCost); g.ratePerSec = Math.Max(0.0, rate); g.growthFactor = Math.Max(1.01, growth);
        generators[id] = g;
    }

    public double IncomePerSecond()
    {
        double total = 0.0;
        foreach (GeneratorEntry g in generators.Values) total += g.ratePerSec * g.count;
        return total * prestigeMultiplier;
    }

    public void Click()
    {
        double gain = clickPower * prestigeMultiplier;
        Currency += gain; LifetimeEarned += gain;
        if (OnCurrencyChanged != null) OnCurrencyChanged(Currency, IncomePerSecond());
    }

    public bool BuyGenerator(string id)
    {
        GeneratorEntry g;
        if (!generators.TryGetValue(id, out g) || Currency < g.CurrentCost) return false;
        Currency -= g.CurrentCost; g.count += 1;
        if (OnCurrencyChanged != null) OnCurrencyChanged(Currency, IncomePerSecond());
        return true;
    }

    private void Update()
    {
        double cps = IncomePerSecond();
        if (cps > 0.0)
        {
            double gain = cps * Time.deltaTime;
            Currency += gain; LifetimeEarned += gain;
            if (OnCurrencyChanged != null) OnCurrencyChanged(Currency, cps);
        }
    }
}
