# Interactions & Forms

## Interactions

### URL as State

Persist meaningful state in the URL so sharing, refreshing, and Back/Forward navigation work:

- Filters, search queries, pagination
- Active tabs, expanded panels
- Selected items, view modes

```tsx
// Use nuqs, useSearchParams, or similar
const [filter, setFilter] = useQueryState('filter')
```

**Deep-link everything that has state.** If a user can reach a view, they should be able to share a link to it.

### Loading States

Prevent loading flicker with intentional timing:

- **Show-delay:** 150-300ms before showing spinner (fast responses never show it)
- **Minimum visible:** 300-500ms once shown (prevents flash)
- **Keep original button label** during loading — add spinner alongside, don't replace text

```tsx
<button disabled={isLoading}>
  {isLoading && <Spinner className="mr-2" />}
  Save Changes
</button>
```

### Optimistic Updates

Update the UI immediately when success is likely:

1. Apply change to UI instantly
2. Send request to server
3. On success: done
4. On failure: show error, rollback or offer undo

Use for: likes, follows, form saves, drag-and-drop reordering.

### Touch (Mobile)

- `touch-action: manipulation` on buttons/controls — prevents double-tap zoom delay
- Use `h-dvh` instead of `h-screen` for proper viewport handling
- Apply `safe-area-inset-*` on fixed elements:

```css
.fixed-bottom-bar {
  padding-bottom: env(safe-area-inset-bottom);
}
```

### Scroll Behavior

- `overscroll-behavior: contain` on modals/drawers — prevents background scroll
- Preserve scroll position on Back/Forward navigation
- Set `scroll-margin-top` on anchor targets for fixed headers:

```css
[id] {
  scroll-margin-top: 80px; /* Height of fixed header */
}
```

---

## Forms

### Submission Behavior

- **Enter submits** when a text input is focused (if single control)
- **Cmd/Ctrl+Enter submits** in `<textarea>` (Enter inserts newline)
- Keep submit button **enabled until in-flight** — allow submitting incomplete forms to surface validation errors
- Disable and show spinner **only during submission**
- Include idempotency key to prevent duplicate submissions

### Validation

- Show errors **next to their fields**, not in a distant summary
- On submit failure, **focus the first error field**
- **Allow any input** in fields — don't block keystrokes for "numbers only" fields, show validation feedback instead
- **Trim whitespace** from values before validation (text replacements add trailing spaces)

### Autofill

- Set meaningful `name` and `autocomplete` attributes for browser autofill:
  ```html
  <input name="email" type="email" autocomplete="email" />
  <input name="phone" type="tel" autocomplete="tel" />
  ```
- Disable spellcheck for emails, codes, usernames: `spellcheck="false"`
- Use correct `type` and `inputmode` for appropriate mobile keyboards

### Destructive Actions

- Require **confirmation** or provide **undo** for destructive actions
- Use AlertDialog components (not `window.confirm`)
- Confirmation button should name the action: "Delete Project" not "OK"
