// Swarm Game Script Library | Versioned Save Slot Manager (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach SaveSlotManager to a persistent GameObject in your bootstrap scene.
//   2. Call SaveSlot(1, payload) and LoadSlot(1) using SaveSlotPayload.

using System;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

[Serializable]
public class SaveSlotPayload
{
    public string playerName = "Player";
    public int level = 1;
    public int score = 0;
    public float health = 100f;
    public float posX = 0f;
    public float posY = 0f;
    public float posZ = 0f;
}

[Serializable]
public class SaveSlotEnvelope
{
    public int schemaVersion = 1;
    public long savedUnixSeconds = 0;
    public SaveSlotPayload payload = new SaveSlotPayload();
}

public class SaveSlotManager : MonoBehaviour
{
    [SerializeField] private string folderName = "saves";
    [SerializeField] private int maxSlots = 3;
    [SerializeField] private int currentSchemaVersion = 1;
    [SerializeField] private bool keepBackup = true;

    public event Action<int> OnSlotSaved;
    public event Action<int, SaveSlotPayload> OnSlotLoaded;

    private string SaveDirectory
    {
        get { return Path.Combine(Application.persistentDataPath, folderName); }
    }

    public string GetSlotPath(int slotId)
    {
        return Path.Combine(SaveDirectory, "slot_" + slotId + ".json");
    }

    public bool IsValidSlot(int slotId)
    {
        return slotId >= 1 && slotId <= maxSlots;
    }

    public bool SlotExists(int slotId)
    {
        return IsValidSlot(slotId) && File.Exists(GetSlotPath(slotId));
    }

    private SaveSlotEnvelope TryReadEnvelope(string path)
    {
        if (!File.Exists(path)) return null;
        try
        {
            SaveSlotEnvelope env = JsonUtility.FromJson<SaveSlotEnvelope>(File.ReadAllText(path));
            if (env == null || env.payload == null || env.schemaVersion <= 0) return null;
            return env;
        }
        catch { return null; }
    }

    public bool SaveSlot(int slotId, SaveSlotPayload payload)
    {
        if (!IsValidSlot(slotId) || payload == null) return false;
        SaveSlotEnvelope envelope = new SaveSlotEnvelope();
        envelope.schemaVersion = currentSchemaVersion;
        envelope.savedUnixSeconds = DateTimeOffset.UtcNow.ToUnixTimeSeconds();
        envelope.payload = payload;

        // Serialize and validate BEFORE touching existing save or backup
        string serialized;
        try
        {
            serialized = JsonUtility.ToJson(envelope, true);
            SaveSlotEnvelope verify = JsonUtility.FromJson<SaveSlotEnvelope>(serialized);
            if (verify == null || verify.payload == null) return false;
        }
        catch { return false; }

        Directory.CreateDirectory(SaveDirectory);
        string path = GetSlotPath(slotId);
        string tmpPath = path + ".tmp";
        string bakPath = path + ".bak";

        if (keepBackup && TryReadEnvelope(path) != null)
        {
            File.Copy(path, bakPath, true);
        }

        File.WriteAllText(tmpPath, serialized);
        if (File.Exists(path)) File.Delete(path);
        File.Move(tmpPath, path);

        if (OnSlotSaved != null) OnSlotSaved(slotId);
        return true;
    }

    public SaveSlotPayload LoadSlot(int slotId)
    {
        if (!IsValidSlot(slotId)) return new SaveSlotPayload();
        string path = GetSlotPath(slotId);
        string[] candidates = new string[] { path, path + ".bak" };
        for (int i = 0; i < candidates.Length; i++)
        {
            SaveSlotEnvelope env = TryReadEnvelope(candidates[i]);
            if (env != null && env.schemaVersion == currentSchemaVersion)
            {
                if (OnSlotLoaded != null) OnSlotLoaded(slotId, env.payload);
                return env.payload;
            }
        }
        return new SaveSlotPayload();
    }

    public bool DeleteSlot(int slotId)
    {
        if (!IsValidSlot(slotId)) return false;
        string path = GetSlotPath(slotId);
        bool found = false;
        string[] suffixes = new string[] { ".bak", ".bak.tmp", ".tmp", "" };
        foreach (string suffix in suffixes)
        {
            string candidate = path + suffix;
            if (File.Exists(candidate))
            {
                File.Delete(candidate);
                found = true;
            }
        }
        return found;
    }

    public List<int> GetOccupiedSlots()
    {
        List<int> occupied = new List<int>();
        for (int i = 1; i <= maxSlots; i++)
        {
            if (SlotExists(i)) occupied.Add(i);
        }
        return occupied;
    }
}
