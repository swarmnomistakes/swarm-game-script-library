// Swarm Game Script Library | Top Down RPG Player Controller (Unity, C#)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Create a Player GameObject with a Rigidbody2D (Gravity Scale 0) and a Collider2D.
//   2. Attach this script. Set Freeze Rotation Z on the Rigidbody2D.
//   3. Optional: assign an Animator that has a float "Speed" parameter.
// Uses the legacy Input Manager axes Horizontal and Vertical (Project Settings > Player).
using UnityEngine;

[RequireComponent(typeof(Rigidbody2D))]
public class TopDownPlayerController : MonoBehaviour
{
    [Header("Movement")]
    [SerializeField] private float moveSpeed = 5f;
    [SerializeField] private float acceleration = 40f;
    [SerializeField] private float deceleration = 50f;
    [SerializeField] private bool normalizeDiagonal = true;

    [Header("Optional Animation")]
    [SerializeField] private Animator animator;
    [SerializeField] private string speedParameter = "Speed";

    private Rigidbody2D body;
    private Vector2 input;
    private Vector2 facing = Vector2.down;

    /// <summary>Last nonzero move direction, useful for attacks and interaction checks.</summary>
    public Vector2 Facing { get { return facing; } }

    /// <summary>Current movement input after optional diagonal normalization.</summary>
    public Vector2 MoveInput { get { return input; } }

    private void Awake()
    {
        body = GetComponent<Rigidbody2D>();
        body.gravityScale = 0f;
    }

    private void Update()
    {
        input = new Vector2(Input.GetAxisRaw("Horizontal"), Input.GetAxisRaw("Vertical"));
        if (normalizeDiagonal && input.sqrMagnitude > 1f)
        {
            input.Normalize();
        }

        if (input.sqrMagnitude > 0.0001f)
        {
            facing = input.normalized;
        }

        if (animator != null && !string.IsNullOrEmpty(speedParameter))
        {
            animator.SetFloat(speedParameter, body.velocity.magnitude);
        }
    }

    private void FixedUpdate()
    {
        Vector2 target = input * moveSpeed;
        float rate = input.sqrMagnitude > 0.0001f ? acceleration : deceleration;
        body.velocity = Vector2.MoveTowards(body.velocity, target, rate * Time.fixedDeltaTime);
    }
}
