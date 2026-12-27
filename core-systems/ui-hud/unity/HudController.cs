// Swarm Game Script Library | HUD and Pause Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach HudController to a Canvas GameObject and assign optional UI Text/Slider/Panel references.
//   2. Uses legacy Input.GetKeyDown(KeyCode.Escape) for pause toggling.

using System;
using UnityEngine;
using UnityEngine.UI;

public class HudController : MonoBehaviour
{
    [SerializeField] private Slider healthSlider;
    [SerializeField] private Text scoreText;
    [SerializeField] private Text toastText;
    [SerializeField] private GameObject pausePanel;
    [SerializeField] private KeyCode pauseKey = KeyCode.Escape;

    public event Action<bool> OnPauseToggled;

    private float maxHealth = 100f;
    private float currentHealth = 100f;
    private int score = 0;
    private float toastTimer = 0f;
    private bool isPaused = false;

    private void Start()
    {
        if (pausePanel != null) pausePanel.SetActive(false);
        RefreshUi();
    }

    private void Update()
    {
        if (Input.GetKeyDown(pauseKey)) TogglePause();
        if (toastTimer > 0f)
        {
            toastTimer -= Time.unscaledDeltaTime;
            if (toastTimer <= 0f && toastText != null) toastText.gameObject.SetActive(false);
        }
    }

    public void SetHealth(float currentVal, float maxVal = -1f)
    {
        if (maxVal > 0f) maxHealth = maxVal;
        currentHealth = Mathf.Clamp(currentVal, 0f, maxHealth);
        RefreshUi();
    }

    public void AddScore(int delta) { score = Mathf.Max(0, score + delta); RefreshUi(); }

    public void ShowToast(string message, float duration = 2f)
    {
        if (toastText != null) { toastText.text = message; toastText.gameObject.SetActive(true); }
        toastTimer = Mathf.Max(0.1f, duration);
    }

    public void TogglePause()
    {
        isPaused = !isPaused;
        Time.timeScale = isPaused ? 0f : 1f;
        if (pausePanel != null) pausePanel.SetActive(isPaused);
        if (OnPauseToggled != null) OnPauseToggled(isPaused);
    }

    private void RefreshUi()
    {
        if (healthSlider != null) { healthSlider.maxValue = maxHealth; healthSlider.value = currentHealth; }
        if (scoreText != null) scoreText.text = "Score: " + score;
    }
}
