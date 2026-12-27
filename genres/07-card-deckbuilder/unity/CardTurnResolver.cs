// Swarm Game Script Library | Card Turn and Effect Resolver (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach CardTurnResolver to the same CombatManager GameObject as DeckManager.
//   2. Call StartTurn(), TryPlayCard(cost, damage, block), and ApplyEnemyDamage(amount).

using System;
using UnityEngine;

public class CardTurnResolver : MonoBehaviour
{
    [SerializeField] private int maxEnergy = 3;
    [SerializeField] private int playerHp = 60;
    [SerializeField] private int enemyHp = 50;

    public event Action<int, int, int, int> OnCombatUpdated;
    public int Energy { get; private set; }
    public int PlayerBlock { get; private set; }

    public void StartTurn() { Energy = maxEnergy; PlayerBlock = 0; Emit(); }

    public bool TryPlayCard(int cost, int damage, int block)
    {
        if (cost > Energy) return false;
        Energy -= cost;
        if (damage > 0) enemyHp = Mathf.Max(0, enemyHp - damage);
        if (block > 0) PlayerBlock += block;
        Emit();
        return true;
    }

    public int ApplyEnemyDamage(int rawDamage)
    {
        int absorbed = Mathf.Min(PlayerBlock, Mathf.Max(0, rawDamage));
        PlayerBlock -= absorbed;
        int unblocked = Mathf.Max(0, rawDamage - absorbed);
        playerHp = Mathf.Max(0, playerHp - unblocked);
        Emit();
        return unblocked;
    }

    private void Emit() { if (OnCombatUpdated != null) OnCombatUpdated(playerHp, enemyHp, Energy, PlayerBlock); }
}
