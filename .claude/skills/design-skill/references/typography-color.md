# Typography, Color & Dark Mode

## Context-Aware Typography

Typography choices depend heavily on context. Don't apply the same rules everywhere.

### Enterprise/SaaS Context

System fonts, Inter, Geist are acceptable choices — they're fast, readable, and don't distract from the work. The interface should be invisible.

```css
/* Acceptable for enterprise/utility interfaces */
font-family: system-ui, -apple-system, sans-serif;
font-family: 'Inter', sans-serif;
font-family: 'Geist', sans-serif;
```

### Creative/Marketing Context

**AVOID these overused fonts:**
- Inter — It's everywhere. It says nothing.
- Roboto — The Android default. Generic.
- Open Sans — The safe choice. Forgettable.
- Arial/Helvetica — Unless it's an intentional Swiss design reference.
- System fonts — Fine for apps, invisible for marketing.

**SEEK distinctive alternatives:**
- **Geometric:** Satoshi, General Sans, Outfit, Space Grotesk
- **Humanist:** Source Serif, Fraunces, Newsreader
- **Display:** Clash Display, Cabinet Grotesk, Bebas Neue
- **Experimental:** Monument Extended, Right Grotesk, Migra

The font should contribute to the personality. If you can swap it for Inter without anyone noticing, you chose wrong.

### Typography Hierarchy (Universal)

- Headlines: 600 weight, tight letter-spacing (-0.02em)
- Body: 400-500 weight, standard tracking
- Labels: 500 weight, slight positive tracking for uppercase
- Scale: 11px, 12px, 13px, 14px (base), 16px, 18px, 24px, 32px, 48px, 64px

### Text Wrapping

Modern CSS for better text wrapping:

```css
/* Headings: balanced line lengths */
h1, h2, h3 {
  text-wrap: balance;
}

/* Body text: avoid orphans/widows */
p {
  text-wrap: pretty;
}
```

- `text-wrap: balance` — distributes text evenly across lines (best for short headings)
- `text-wrap: pretty` — prevents orphans/single words on last line (best for paragraphs)

### Numeric Data

- Use `tabular-nums` for numbers that need columnar alignment (tables, prices, scores)
- Use the ellipsis character `...` not three periods `...`
- Format numbers, dates, currencies for user's locale

---

## Color Strategy

### Enterprise Context: Color for Meaning

Gray builds structure. Color only appears when it communicates: status, action, error, success. Decorative color is noise.

When building data-heavy interfaces, ask whether each use of color is earning its place. Score bars don't need traffic-light colors — typography can do the hierarchy work.

### Creative Context: Color as Expression

Color can be the entire personality. Commit to a palette with conviction:

- **Monochromatic drama** — One hue, full range of values
- **High contrast pairs** — Black/yellow, navy/coral, forest/gold
- **Unexpected neutrals** — Olive, mauve, slate, sand instead of gray
- **Bold primaries** — Unapologetic red, blue, yellow used directly
- **Neon accents** — Electric highlights against dark backgrounds

### Color Foundation Options

- **Warm foundations** (creams, warm grays) — approachable, comfortable, human
- **Cool foundations** (slate, blue-gray) — professional, trustworthy, serious
- **Pure neutrals** (true grays, black/white) — minimal, bold, technical
- **Tinted foundations** (slight color cast) — distinctive, memorable, branded
- **Dark foundations** — technical, focused, premium, immersive

### Contrast & Accessibility

**Prefer APCA over WCAG 2** for more accurate perceptual contrast. APCA (Accessible Perceptual Contrast Algorithm) better reflects how humans actually perceive contrast.

- **Interactive states increase contrast** — `:hover`, `:active`, `:focus` should have MORE contrast than rest state
- **Don't rely on color alone** — always include text labels, icons, or patterns alongside color indicators
- **Use colorblind-friendly palettes** for charts and data visualization

### Browser Integration

```html
<!-- Match browser UI to your background -->
<meta name="theme-color" content="#000000">
```

```css
/* Ensure scrollbars have proper contrast in dark mode */
html {
  color-scheme: dark;
}
```

---

## Dark Mode Considerations

**Borders over shadows** — Shadows are less visible on dark backgrounds. Use borders for definition. A border at 10-15% white opacity is often enough.

**Adjust semantic colors** — Status colors often need desaturation for dark backgrounds to avoid feeling harsh.

**Same structure, different values** — The hierarchy system still applies with inverted values.

**Dark as default for creative** — Dark interfaces feel premium, immersive, dramatic. Consider dark-first for entertainment, gaming, creative tools.
