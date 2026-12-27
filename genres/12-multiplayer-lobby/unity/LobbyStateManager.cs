// Swarm Game Script Library | Multiplayer Lobby State Manager (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach LobbyStateManager to a Lobby GameObject.
//   2. No network calls or Input System dependency; connect to your transport layer.

using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class LobbyPlayerEntry
{
    public int peerId;
    public string displayName;
    public bool isReady;
}

public class LobbyStateManager : MonoBehaviour
{
    [SerializeField] private int maxPlayers = 4;
    public event Action OnLobbyUpdated;
    public event Action<string> OnMatchReady;

    public string RoomCode { get; private set; }
    public int HostPeerId { get; private set; }
    private readonly List<LobbyPlayerEntry> players = new List<LobbyPlayerEntry>();
    public List<LobbyPlayerEntry> Players { get { return players; } }

    public void CreateLobby(int hostId, string hostName, string code = "SWARM1")
    {
        RoomCode = code.ToUpperInvariant(); HostPeerId = hostId; players.Clear(); JoinPlayer(hostId, hostName);
    }

    public bool JoinPlayer(int peerId, string displayName)
    {
        for (int i = 0; i < players.Count; i++) if (players[i].peerId == peerId) return true;
        if (players.Count >= maxPlayers) return false;
        LobbyPlayerEntry entry = new LobbyPlayerEntry();
        entry.peerId = peerId; entry.displayName = displayName; entry.isReady = false;
        players.Add(entry);
        if (OnLobbyUpdated != null) OnLobbyUpdated();
        return true;
    }

    public void LeavePlayer(int peerId)
    {
        players.RemoveAll(delegate(LobbyPlayerEntry p) { return p.peerId == peerId; });
        if (peerId == HostPeerId) HostPeerId = players.Count > 0 ? players[0].peerId : -1;
        if (OnLobbyUpdated != null) OnLobbyUpdated();
    }

    public bool SetReady(int peerId, bool ready)
    {
        for (int i = 0; i < players.Count; i++)
        {
            if (players[i].peerId == peerId)
            {
                players[i].isReady = ready;
                if (OnLobbyUpdated != null) OnLobbyUpdated();
                if (CanStartMatch() && OnMatchReady != null) OnMatchReady(RoomCode);
                return true;
            }
        }
        return false;
    }

    public bool CanStartMatch()
    {
        if (players.Count < 2) return false;
        for (int i = 0; i < players.Count; i++) if (!players[i].isReady) return false;
        return true;
    }
}
