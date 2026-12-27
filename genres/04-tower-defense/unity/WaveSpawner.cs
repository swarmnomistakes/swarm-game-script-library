// Swarm Game Script Library | Tower Defense Wave Spawner (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach WaveSpawner to a spawn point GameObject and assign enemyPrefab.
//   2. Call StartNextWave() from a button or game manager.

using System;
using UnityEngine;

public class WaveSpawner : MonoBehaviour
{
    [SerializeField] private GameObject enemyPrefab;
    [SerializeField] private int baseEnemyCount = 5;
    [SerializeField] private int growthPerWave = 3;
    [SerializeField] private float spawnInterval = 0.8f;

    public event Action<int> OnWaveStarted;
    public event Action<int> OnWaveCleared;

    private int currentWave = 0;
    private int pendingSpawns = 0;
    private int aliveCount = 0;
    private float spawnTimer = 0f;

    public void StartNextWave()
    {
        currentWave += 1;
        pendingSpawns = baseEnemyCount + (currentWave - 1) * growthPerWave;
        spawnTimer = 0f;
        if (OnWaveStarted != null) OnWaveStarted(currentWave);
    }

    private void Update()
    {
        if (pendingSpawns <= 0) return;
        spawnTimer -= Time.deltaTime;
        if (spawnTimer <= 0f)
        {
            spawnTimer = spawnInterval;
            pendingSpawns -= 1;
            aliveCount += 1;
            if (enemyPrefab != null) Instantiate(enemyPrefab, transform.position, Quaternion.identity);
        }
    }

    public void NotifyEnemyRemoved()
    {
        aliveCount = Mathf.Max(0, aliveCount - 1);
        if (aliveCount == 0 && pendingSpawns == 0 && OnWaveCleared != null) OnWaveCleared(currentWave);
    }
}
