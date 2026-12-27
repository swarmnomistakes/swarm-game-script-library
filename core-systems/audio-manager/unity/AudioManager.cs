// Swarm Game Script Library | Pooled Audio Manager (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach AudioManager to a persistent GameObject.
//   2. Call PlaySfx(clip) and PlayMusic(clip) from gameplay scripts.

using System.Collections.Generic;
using UnityEngine;

public class AudioManager : MonoBehaviour
{
    [SerializeField] private int sfxPoolSize = 8;
    [Range(0f, 1f)] [SerializeField] private float masterVolume = 1f;
    [Range(0f, 1f)] [SerializeField] private float sfxVolume = 0.85f;
    [Range(0f, 1f)] [SerializeField] private float musicVolume = 0.6f;

    private readonly List<AudioSource> sfxPool = new List<AudioSource>();
    private AudioSource musicSource;
    private int poolCursor = 0;
    private bool isMuted = false;

    private void Awake()
    {
        musicSource = gameObject.AddComponent<AudioSource>();
        musicSource.loop = true;
        musicSource.playOnAwake = false;
        int count = Mathf.Max(1, sfxPoolSize);
        for (int i = 0; i < count; i++)
        {
            AudioSource src = gameObject.AddComponent<AudioSource>();
            src.playOnAwake = false;
            sfxPool.Add(src);
        }
        ApplyVolumes();
    }

    public void PlaySfx(AudioClip clip, float volumeScale = 1f, float pitchJitter = 0.05f)
    {
        if (clip == null || isMuted || sfxPool.Count == 0) return;
        AudioSource src = sfxPool[poolCursor];
        poolCursor = (poolCursor + 1) % sfxPool.Count;
        src.pitch = 1f + Random.Range(-pitchJitter, pitchJitter);
        src.PlayOneShot(clip, Mathf.Clamp01(volumeScale) * sfxVolume * masterVolume);
    }

    public void PlayMusic(AudioClip clip)
    {
        if (clip == null || (musicSource.clip == clip && musicSource.isPlaying)) return;
        musicSource.clip = clip;
        musicSource.volume = isMuted ? 0f : musicVolume * masterVolume;
        musicSource.Play();
    }

    public void StopMusic() { if (musicSource != null) musicSource.Stop(); }
    public void SetMute(bool muted) { isMuted = muted; ApplyVolumes(); }

    public void SetVolumes(float master, float sfx, float music)
    {
        masterVolume = Mathf.Clamp01(master);
        sfxVolume = Mathf.Clamp01(sfx);
        musicVolume = Mathf.Clamp01(music);
        ApplyVolumes();
    }

    private void ApplyVolumes()
    {
        if (musicSource != null) musicSource.volume = isMuted ? 0f : musicVolume * masterVolume;
    }
}
