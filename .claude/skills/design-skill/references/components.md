# Component Craft & Navigation

## Component Craft

### Card Layouts

Monotonous card layouts are lazy design. A metric card doesn't have to look like a plan card doesn't have to look like a settings card.

Design each card's internal structure for its specific content — but keep the surface treatment consistent: same border weight, shadow depth, corner radius, padding scale. Cohesion comes from the container, not from forcing every card into the same template.

### Isolated Controls

UI controls deserve container treatment. Date pickers, filters, dropdowns should feel like crafted objects, not plain text with click handlers.

**Never use native form elements for styled UI.** Native `<select>`, `<input type="date">` render OS-native elements that cannot be styled. Build custom components:

- Custom select: trigger button + positioned dropdown menu
- Custom date picker: input + calendar popover
- Custom checkbox/radio: styled div with state management

**Custom select triggers must use `display: inline-flex` with `white-space: nowrap`** to keep text and chevron icons on the same row.

### Monospace for Data

Numbers, IDs, codes, timestamps belong in monospace. Use `tabular-nums` for columnar alignment.

```css
font-variant-numeric: tabular-nums;
font-family: 'SF Mono', 'Fira Code', monospace;
```

### Iconography

Use **Phosphor Icons** (`@phosphor-icons/react`) or **Lucide** (`lucide-react`). Icons clarify, not decorate — if removing an icon loses no meaning, remove it.

For creative contexts, consider custom or thematic icon sets that match the personality.

### Contrast Hierarchy

Build a four-level system: foreground (primary) -> secondary -> muted -> faint. Use all four consistently.

```css
--foreground: hsl(0 0% 9%);
--secondary: hsl(0 0% 32%);
--muted: hsl(0 0% 55%);
--faint: hsl(0 0% 75%);
```

---

## Navigation Context

Screens need grounding. A data table floating in space feels like a component demo, not a product. Consider including:

- **Navigation** — sidebar or top nav showing where you are
- **Location indicator** — breadcrumbs, page title, active nav state
- **User context** — who's logged in, what workspace/org

When building sidebars, consider using the same background as main content with a subtle border for separation (Linear, Vercel approach).
