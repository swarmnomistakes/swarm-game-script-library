// Swarm Game Script Library | Turn Based Grid Roguelike Baseline (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach GridRoguelikeBaseline to a GameManager GameObject.
//   2. Call GenerateFloor(seed) and StepPlayer(direction). No Input System dependency.

using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class RoguelikeEnemy { public Vector2Int pos; public int hp; }

public class GridRoguelikeBaseline : MonoBehaviour
{
    [SerializeField] private int width = 24;
    [SerializeField] private int height = 16;

    public event Action<int, Vector2Int, int> OnTurnResolved;
    private int[,] tiles;
    private readonly List<RoguelikeEnemy> enemies = new List<RoguelikeEnemy>();

    public Vector2Int PlayerPos { get; private set; }
    public int PlayerHp { get; private set; }
    public int TurnCount { get; private set; }

    public void GenerateFloor(int seed)
    {
        System.Random rng = new System.Random(seed);
        tiles = new int[width, height];
        for (int y = 0; y < height; y++)
            for (int x = 0; x < width; x++)
                tiles[x, y] = (x == 0 || y == 0 || x == width - 1 || y == height - 1) ? 1 : 0;
        for (int i = 0; i < (width * height) / 8; i++) tiles[rng.Next(2, width - 2), rng.Next(2, height - 2)] = 1;
        PlayerPos = new Vector2Int(2, 2); tiles[2, 2] = 0; PlayerHp = 20; TurnCount = 0;
        enemies.Clear();
        RoguelikeEnemy e = new RoguelikeEnemy(); e.pos = new Vector2Int(width - 3, height - 3); e.hp = 10;
        tiles[e.pos.x, e.pos.y] = 0; enemies.Add(e);
    }

    public bool IsWalkable(Vector2Int cell)
    {
        return tiles != null && cell.x >= 0 && cell.y >= 0 && cell.x < width && cell.y < height && tiles[cell.x, cell.y] == 0;
    }

    public void StepPlayer(Vector2Int delta)
    {
        if (PlayerHp <= 0 || tiles == null) return;
        Vector2Int target = PlayerPos + delta;
        for (int i = 0; i < enemies.Count; i++)
        {
            if (enemies[i].hp > 0 && enemies[i].pos == target)
            {
                enemies[i].hp -= 5; StepEnemies(); TurnCount += 1;
                if (OnTurnResolved != null) OnTurnResolved(TurnCount, PlayerPos, PlayerHp);
                return;
            }
        }
        if (IsWalkable(target)) PlayerPos = target;
        StepEnemies(); TurnCount += 1;
        if (OnTurnResolved != null) OnTurnResolved(TurnCount, PlayerPos, PlayerHp);
    }

    private void StepEnemies()
    {
        for (int i = 0; i < enemies.Count; i++)
        {
            RoguelikeEnemy e = enemies[i];
            if (e.hp <= 0) continue;
            int dx = PlayerPos.x - e.pos.x, dy = PlayerPos.y - e.pos.y;
            Vector2Int step = Mathf.Abs(dx) >= Mathf.Abs(dy)
                ? new Vector2Int(dx > 0 ? 1 : (dx < 0 ? -1 : 0), 0)
                : new Vector2Int(0, dy > 0 ? 1 : (dy < 0 ? -1 : 0));
            Vector2Int cand = e.pos + step;
            if (cand == PlayerPos) PlayerHp = Mathf.Max(0, PlayerHp - 3);
            else if (IsWalkable(cand)) e.pos = cand;
        }
    }
}
