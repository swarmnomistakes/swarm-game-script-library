// Swarm Game Script Library | Generic Object Pool (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
// 1. Use ObjectPool.cs alongside PoolTtlTracker.cs in your unity project.
// 2. Headless-friendly logic with zero external network calls or dependencies.

using System;
using System.Collections.Generic;

public class ObjectPool<T>
{
    private readonly Stack<T> available = new Stack<T>();
    private readonly Func<T> factory;

    public ObjectPool(Func<T> factoryFunc, int prewarm)
    {
        factory = factoryFunc;
        for (int i = 0; i < prewarm; i++) available.Push(factory());
    }

    public T Acquire() { return available.Count > 0 ? available.Pop() : factory(); }
    public void Release(T item) { if (item != null) available.Push(item); }
    public int AvailableCount { get { return available.Count; } }
}
