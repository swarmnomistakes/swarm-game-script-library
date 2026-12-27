// Swarm Game Script Library | 2D Platformer Player Controller (Unity, csharp)
// License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
//
// Setup:
//   1. Attach PlatformerController2D to a GameObject with Rigidbody2D and Collider2D.
//   2. Assign groundCheck Transform and groundLayer mask; uses legacy Input Manager Horizontal and Jump.

using UnityEngine;

[RequireComponent(typeof(Rigidbody2D))]
public class PlatformerController2D : MonoBehaviour
{
    [SerializeField] private float moveSpeed = 8f;
    [SerializeField] private float acceleration = 60f;
    [SerializeField] private float jumpVelocity = 14f;
    [SerializeField] private float coyoteTime = 0.12f;
    [SerializeField] private float jumpBufferTime = 0.12f;
    [SerializeField] private float jumpCutMultiplier = 0.5f;
    [SerializeField] private Transform groundCheck;
    [SerializeField] private float groundRadius = 0.18f;
    [SerializeField] private LayerMask groundLayer;

    private Rigidbody2D rb;
    private float coyoteCounter = 0f;
    private float jumpBufferCounter = 0f;

    private void Awake() { rb = GetComponent<Rigidbody2D>(); rb.freezeRotation = true; }

    private void Update()
    {
        bool grounded = groundCheck != null && Physics2D.OverlapCircle(groundCheck.position, groundRadius, groundLayer) != null;
        coyoteCounter = grounded ? coyoteTime : Mathf.Max(0f, coyoteCounter - Time.deltaTime);
        jumpBufferCounter = Input.GetButtonDown("Jump") ? jumpBufferTime : Mathf.Max(0f, jumpBufferCounter - Time.deltaTime);
        if (jumpBufferCounter > 0f && coyoteCounter > 0f)
        {
            rb.velocity = new Vector2(rb.velocity.x, jumpVelocity);
            jumpBufferCounter = 0f; coyoteCounter = 0f;
        }
        if (Input.GetButtonUp("Jump") && rb.velocity.y > 0f) rb.velocity = new Vector2(rb.velocity.x, rb.velocity.y * jumpCutMultiplier);
    }

    private void FixedUpdate()
    {
        float nextX = Mathf.MoveTowards(rb.velocity.x, Input.GetAxisRaw("Horizontal") * moveSpeed, acceleration * Time.fixedDeltaTime);
        rb.velocity = new Vector2(nextX, rb.velocity.y);
    }
}
