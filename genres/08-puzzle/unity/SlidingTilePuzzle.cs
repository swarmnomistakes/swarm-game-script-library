// Swarm Game Script Library | Sliding Tile Puzzle Baseline (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach SlidingTilePuzzle to a PuzzleManager GameObject.
//   2. Call ShuffleBoard(80) and TryMoveTile(index) from UI buttons. No Input System dependency.

using System;
using System.Collections.Generic;
using UnityEngine;

public class SlidingTilePuzzle : MonoBehaviour
{
    [SerializeField] private int gridSize = 4;
    public event Action<int[], int> OnBoardChanged;
    public event Action<int> OnPuzzleSolved;

    private int[] tiles;
    public int Moves { get; private set; }

    private void Awake() { ResetBoard(gridSize); }

    public void ResetBoard(int size)
    {
        gridSize = Mathf.Clamp(size, 2, 8);
        int total = gridSize * gridSize;
        tiles = new int[total];
        for (int i = 0; i < total - 1; i++) tiles[i] = i + 1;
        tiles[total - 1] = 0; Moves = 0;
        if (OnBoardChanged != null) OnBoardChanged(tiles, Moves);
    }

    public void ShuffleBoard(int steps)
    {
        ResetBoard(gridSize);
        int count = Mathf.Max(10, steps);
        for (int i = 0; i < count; i++)
        {
            int blank = Array.IndexOf(tiles, 0);
            List<int> adj = GetAdjacent(blank);
            int pick = adj[UnityEngine.Random.Range(0, adj.Count)];
            tiles[blank] = tiles[pick]; tiles[pick] = 0;
        }
        Moves = 0;
        if (OnBoardChanged != null) OnBoardChanged(tiles, Moves);
    }

    public bool TryMoveTile(int index)
    {
        if (tiles == null || index < 0 || index >= tiles.Length) return false;
        int blank = Array.IndexOf(tiles, 0);
        if (!GetAdjacent(blank).Contains(index)) return false;
        tiles[blank] = tiles[index]; tiles[index] = 0; Moves += 1;
        if (OnBoardChanged != null) OnBoardChanged(tiles, Moves);
        if (IsSolved() && OnPuzzleSolved != null) OnPuzzleSolved(Moves);
        return true;
    }

    public bool IsSolved()
    {
        for (int i = 0; i < tiles.Length - 1; i++) if (tiles[i] != i + 1) return false;
        return tiles[tiles.Length - 1] == 0;
    }

    private List<int> GetAdjacent(int idx)
    {
        int r = idx / gridSize, c = idx % gridSize;
        List<int> list = new List<int>();
        if (r > 0) list.Add((r - 1) * gridSize + c);
        if (r < gridSize - 1) list.Add((r + 1) * gridSize + c);
        if (c > 0) list.Add(r * gridSize + (c - 1));
        if (c < gridSize - 1) list.Add(r * gridSize + (c + 1));
        return list;
    }
}
