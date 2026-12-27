// Swarm Game Script Library | Card Deck and Hand Manager (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach DeckManager to a CombatManager GameObject.
//   2. Call SetupDeck(), DrawCards(5), and PlayFromHand(index). No Input System required.

using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class CardEntry
{
    public string cardId = "strike";
    public string title = "Strike";
    public int cost = 1;
    public int damage = 6;
    public int block = 0;
}

public class DeckManager : MonoBehaviour
{
    private readonly List<CardEntry> drawPile = new List<CardEntry>();
    private readonly List<CardEntry> hand = new List<CardEntry>();
    private readonly List<CardEntry> discardPile = new List<CardEntry>();

    public event Action OnHandChanged;
    public List<CardEntry> Hand { get { return hand; } }

    public void SetupDeck(List<CardEntry> startingCards)
    {
        drawPile.Clear(); hand.Clear(); discardPile.Clear();
        if (startingCards != null) drawPile.AddRange(startingCards);
        Shuffle(drawPile);
        if (OnHandChanged != null) OnHandChanged();
    }

    public int DrawCards(int count)
    {
        int drawn = 0;
        for (int i = 0; i < count; i++)
        {
            if (drawPile.Count == 0)
            {
                if (discardPile.Count == 0) break;
                drawPile.AddRange(discardPile); discardPile.Clear(); Shuffle(drawPile);
            }
            int last = drawPile.Count - 1;
            hand.Add(drawPile[last]); drawPile.RemoveAt(last); drawn += 1;
        }
        if (OnHandChanged != null) OnHandChanged();
        return drawn;
    }

    public CardEntry PlayFromHand(int index)
    {
        if (index < 0 || index >= hand.Count) return null;
        CardEntry card = hand[index]; hand.RemoveAt(index); discardPile.Add(card);
        if (OnHandChanged != null) OnHandChanged();
        return card;
    }

    public void DiscardHand() { discardPile.AddRange(hand); hand.Clear(); if (OnHandChanged != null) OnHandChanged(); }

    private void Shuffle(List<CardEntry> list)
    {
        for (int i = list.Count - 1; i > 0; i--)
        {
            int j = UnityEngine.Random.Range(0, i + 1);
            CardEntry tmp = list[i]; list[i] = list[j]; list[j] = tmp;
        }
    }
}
