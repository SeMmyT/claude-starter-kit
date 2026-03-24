# Animation Guidelines

### Reduced Motion (Required)

**Always respect `prefers-reduced-motion`.** Some users experience motion sickness, vestibular disorders, or simply prefer less movement.

```css
/* Provide reduced-motion alternative */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

Or selectively reduce specific animations while keeping essential feedback.

### Animation Principles (Universal)

- **GPU-accelerated only:** Use `transform` and `opacity` — avoid `width`, `height`, `top`, `left`
- **Interruptible:** Animations should be cancelable by user input
- **Never `transition: all`:** Explicitly list only properties you intend to animate

### Enterprise Context

- 150ms for micro-interactions, 200-250ms for larger transitions
- Easing: `cubic-bezier(0.25, 1, 0.5, 1)`
- Subtle, functional animations only
- No spring/bouncy effects

```css
/* Enterprise transitions */
transition: opacity 150ms cubic-bezier(0.25, 1, 0.5, 1),
            transform 150ms cubic-bezier(0.25, 1, 0.5, 1);
```

### Creative Context

Animation can be part of the personality:

- **Playful bounce** — Spring physics for joyful interfaces
- **Dramatic reveals** — Staggered entrances, scale transforms
- **Micro-delights** — Hover states that surprise
- **Scroll animations** — Parallax, reveals, transformations

```css
/* Playful spring */
transition: transform 400ms cubic-bezier(0.34, 1.56, 0.64, 1);

/* Dramatic entrance */
@keyframes slideUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
```

One surprising animation moment per page is more memorable than animation everywhere.
