// Swarm Game Script Library | Combat Damage and I-Frames (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use DamageCalculator.cs alongside IframeTimer.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System.Collections.Generic;
using UnityEngine;

public enum DamageType { Physical, Fire, Ice, True }

public struct DamagePacket
{
    public float Amount;
    public DamageType Type;
    public float CritMult;
    public string SourceId;

    public DamagePacket(float amount, DamageType type = DamageType.Physical, float critMult = 1f, string sourceId = "")
    {
        Amount = amount;
        Type = type;
        CritMult = critMult;
        SourceId = sourceId;
    }
}

public static class DamageCalculator
{
    public static float Compute(float rawDamage, float armor, float critMult)
    {
        if (rawDamage <= 0f) return 0f;
        float scaled = rawDamage * Mathf.Max(1f, critMult);
        float reduction = 100f / (100f + Mathf.Max(0f, armor));
        return Mathf.Max(1f, scaled * reduction);
    }

    public static float ComputePacket(DamagePacket packet, float armor = 0f, Dictionary<DamageType, float> resistances = null)
    {
        if (packet.Amount <= 0f) return 0f;
        if (packet.Type == DamageType.True) return Mathf.Max(1f, packet.Amount * Mathf.Max(1f, packet.CritMult));
        float effArmor = packet.Type == DamageType.Physical ? armor : 0f;
        float baseDmg = Compute(packet.Amount, effArmor, packet.CritMult);
        float resist = 0f;
        if (resistances != null) resistances.TryGetValue(packet.Type, out resist);
        resist = Mathf.Clamp(resist, -1f, 0.9f);
        return Mathf.Max(1f, baseDmg * (1f - resist));
    }
}
