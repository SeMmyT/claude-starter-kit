# Performance Checklist & React Design Patterns

## Performance Checklist

Design decisions that affect performance. Keep these in mind during implementation.

### Network & Loading

- **POST/PATCH/DELETE:** Complete in <500ms
- **Preconnect** to CDN/API origins: `<link rel="preconnect" href="https://cdn.example.com">`
- **Preload critical fonts** to prevent flash of unstyled text
- **Lazy-load** images below the fold
- **Explicit image dimensions** — prevent Cumulative Layout Shift (CLS)

### Lists & Data

- **Virtualize lists** with 50+ items (use `virtua`, `react-window`, or `content-visibility: auto`)
- **Paginate** large datasets instead of infinite scroll where possible

### Fonts

- **Subset fonts** — only ship code points you use
- Limit variable font axes to what you need
- Use `font-display: swap` or `optional` depending on importance

### CSS

- Avoid animating `width`, `height`, `top`, `left` — use `transform` and `opacity`
- Minimize `backdrop-filter: blur()` on large surfaces — expensive on mobile
- Don't apply `will-change` except during active animations

---

## React Design Patterns

> **Performance patterns are in the `/react-best-practices` skill.**
> This section covers design-specific React patterns only.

### Component Libraries

Use accessible headless primitives — they handle keyboard navigation, ARIA, and focus management:

- **Radix UI** — most popular, great defaults
- **React Aria** (Adobe) — most comprehensive accessibility
- **Base UI** (MUI) — minimal, flexible

**Don't mix primitive systems** on the same interaction surface. Pick one and commit.

### Styling Utilities

Use the `cn()` utility (clsx + tailwind-merge) for conditional class composition:

```tsx
import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

// Usage
<button className={cn(
  'px-4 py-2 rounded',
  isActive && 'bg-blue-500',
  className
)} />
```

### Animation Libraries

- **motion/react** (formerly framer-motion) — for JS-driven animations, gestures, layout animations
- **tw-animate-css** — for Tailwind entrance/exit animations
- Respect `prefers-reduced-motion` in motion components:

```tsx
import { motion, useReducedMotion } from 'motion/react'

const shouldReduceMotion = useReducedMotion()
```

### Navigation

- Use `<Link>` from your router (React Router, Next.js), never `<button onClick={navigate}>`
- Preserve browser behaviors: Cmd/Ctrl+Click opens new tab, middle-click works, right-click shows context menu
- Use `<a>` with `target="_blank" rel="noopener noreferrer"` for external links

### Form Libraries

- **React Hook Form** — for complex forms with validation
- Integrate with **Zod** schemas for type-safe validation
- Use `<Controller>` for custom inputs from Radix/etc:

```tsx
<Controller
  name="status"
  control={control}
  render={({ field }) => (
    <Select value={field.value} onValueChange={field.onChange}>
      {/* Radix Select options */}
    </Select>
  )}
/>
```
