# Creative Enhancements

For marketing pages, landing pages, and creative contexts, consider these techniques:

### Background Textures

```css
/* Subtle noise overlay */
background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E");
opacity: 0.03;

/* Grain effect */
background: linear-gradient(transparent, transparent),
  url('/noise.png');
background-blend-mode: overlay;
```

### Gradient Techniques

```css
/* Mesh gradient (approximation) */
background:
  radial-gradient(at 40% 20%, hsla(28,100%,74%,1) 0, transparent 50%),
  radial-gradient(at 80% 0%, hsla(189,100%,56%,1) 0, transparent 50%),
  radial-gradient(at 0% 50%, hsla(355,100%,93%,1) 0, transparent 50%);

/* Avoid: the generic AI gradient */
/* background: linear-gradient(to right, #667eea, #764ba2); */
```

### Unexpected Layouts

- **Overlapping elements** — Cards that break grid boundaries
- **Rotated sections** — Subtle 1-2 degree rotations for energy
- **Mixed media** — Photography meeting illustration meeting typography
- **Scroll-triggered reveals** — Content that earns attention through interaction
- **Broken grids** — Intentional misalignment that creates tension

### Visual Effects (Use Sparingly)

```css
/* Glassmorphism (when appropriate) */
backdrop-filter: blur(10px);
background: rgba(255, 255, 255, 0.1);

/* Glow effects */
box-shadow: 0 0 40px rgba(99, 102, 241, 0.3);

/* Text gradients */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
```
