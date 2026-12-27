// Swarm Game Script Library | Tower Defense Targeting Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach TowerTargeting to a tower GameObject and tag enemies with 'Enemy'.
//   2. No Input System dependency; fires automatically when enemies enter range.

using System;
using UnityEngine;

public class TowerTargeting : MonoBehaviour
{
    [SerializeField] private float range = 6f;
    [SerializeField] private float fireInterval = 0.75f;
    [SerializeField] private float damage = 20f;
    [SerializeField] private string enemyTag = "Enemy";

    public event Action<GameObject, float> OnTowerFired;
    private float cooldown = 0f;

    private void Update()
    {
        if (cooldown > 0f) { cooldown -= Time.deltaTime; return; }
        GameObject target = FindClosestEnemy();
        if (target != null)
        {
            cooldown = fireInterval;
            target.SendMessage("ApplyDamage", damage, SendMessageOptions.DontRequireReceiver);
            if (OnTowerFired != null) OnTowerFired(target, damage);
        }
    }

    private GameObject FindClosestEnemy()
    {
        GameObject[] enemies = GameObject.FindGameObjectsWithTag(enemyTag);
        GameObject best = null;
        float bestSqr = range * range;
        Vector3 origin = transform.position;
        for (int i = 0; i < enemies.Length; i++)
        {
            float sqr = (enemies[i].transform.position - origin).sqrMagnitude;
            if (sqr <= bestSqr) { bestSqr = sqr; best = enemies[i]; }
        }
        return best;
    }
}
