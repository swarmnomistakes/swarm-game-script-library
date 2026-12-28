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
    private readonly HashSet<T> pooledSet = new HashSet<T>(new IdentityComparer());

    private sealed class IdentityComparer : IEqualityComparer<T>
    {
        public bool Equals(T x, T y)
        {
            if (typeof(T).IsValueType) return EqualityComparer<T>.Default.Equals(x, y);
            return ReferenceEquals(x, y);
        }

        public int GetHashCode(T obj)
        {
            if (ReferenceEquals(obj, null)) return 0;
            if (typeof(T).IsValueType) return EqualityComparer<T>.Default.GetHashCode(obj);
            return System.Runtime.CompilerServices.RuntimeHelpers.GetHashCode(obj);
        }
    }
    private readonly Dictionary<T, int> leasedValues = new Dictionary<T, int>();
    private readonly Func<T> factory;

    public ObjectPool(Func<T> factoryFunc, int prewarm)
    {
        factory = factoryFunc;
        for (int i = 0; i < prewarm; i++)
        {
            T item = factory();
            if (typeof(T).IsValueType)
            {
                if (item != null) available.Push(item);
            }
            else if (pooledSet.Add(item)) available.Push(item);
        }
    }

    public T Acquire()
    {
        T item;
        if (available.Count > 0)
        {
            item = available.Pop();
            if (!typeof(T).IsValueType) pooledSet.Remove(item);
        }
        else item = factory();
        if (typeof(T).IsValueType && item != null)
        {
            int count;
            leasedValues.TryGetValue(item, out count);
            leasedValues[item] = count + 1;
        }
        return item;
    }

    public bool Release(T item)
    {
        if (item == null) return false;
        if (typeof(T).IsValueType)
        {
            int count;
            if (leasedValues.TryGetValue(item, out count) && count > 0)
            {
                if (count == 1) leasedValues.Remove(item);
                else leasedValues[item] = count - 1;
            }
            else if (available.Contains(item)) return false;
            available.Push(item);
            return true;
        }
        if (!pooledSet.Add(item)) return false;
        available.Push(item);
        return true;
    }

    public int AvailableCount { get { return available.Count; } }
}
