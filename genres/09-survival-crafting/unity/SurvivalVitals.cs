// Swarm Game Script Library | Survival Vitals and Day Cycle (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach SurvivalVitals to a player GameObject.
//   2. Subscribe to OnVitalsChanged and OnPlayerDied. No Input System required.

using System;
using UnityEngine;

public class SurvivalVitals : MonoBehaviour
{
    [SerializeField] private float maxHealth = 100f;
    [SerializeField] private float hungerDrainPerSec = 0.8f;
    [SerializeField] private float thirstDrainPerSec = 1.2f;
    [SerializeField] private float starvationDamagePerSec = 2.5f;
    [SerializeField] private float dayLengthSeconds = 120f;

    public event Action<float, float, float> OnVitalsChanged;
    public event Action OnPlayerDied;

    public float Health { get; private set; }
    public float Hunger { get; private set; }
    public float Thirst { get; private set; }
    public int DayNumber { get; private set; }
    public float TimeOfDay { get; private set; }

    private void Awake() { Health = maxHealth; Hunger = 100f; Thirst = 100f; DayNumber = 1; TimeOfDay = 0.25f; }

    private void Update()
    {
        if (Health <= 0f) return;
        float dt = Time.deltaTime;
        Hunger = Mathf.Max(0f, Hunger - hungerDrainPerSec * dt);
        Thirst = Mathf.Max(0f, Thirst - thirstDrainPerSec * dt);
        if (Hunger <= 0f || Thirst <= 0f) Health = Mathf.Max(0f, Health - starvationDamagePerSec * dt);
        TimeOfDay += dt / Mathf.Max(1f, dayLengthSeconds);
        if (TimeOfDay >= 1f) { TimeOfDay -= 1f; DayNumber += 1; }
        if (OnVitalsChanged != null) OnVitalsChanged(Health, Hunger, Thirst);
        if (Health <= 0f && OnPlayerDied != null) OnPlayerDied();
    }

    public void ConsumeSupplies(float food, float water, float heal)
    {
        Hunger = Mathf.Clamp(Hunger + food, 0f, 100f);
        Thirst = Mathf.Clamp(Thirst + water, 0f, 100f);
        Health = Mathf.Clamp(Health + heal, 0f, maxHealth);
        if (OnVitalsChanged != null) OnVitalsChanged(Health, Hunger, Thirst);
    }
}
