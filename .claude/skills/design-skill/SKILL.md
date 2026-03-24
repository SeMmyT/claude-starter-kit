# Design Skill

Build visually polished UI — HTML pages, landing pages, dashboards, components. Applies design philosophy from reference files for typography, color, animation, layout, and interactions.

## When To Use

Trigger when: building HTML/CSS, creating landing pages, designing UI components, styling dashboards, any visual design work. Also trigger on "make it look good", "design this", "build an HTML page", "style this".

Do NOT trigger for: pure backend code, API-only work, CLI tools, scripts with no visual output.

## Procedure

0. **Check prefab library first**: Before building any UI component, search the local prefab library:
   ```bash
   bash ~/.claude/prefab-library/prefab-cli.sh search <component-type> --category design
   ```
   If a matching design prefab exists, start from it and customize rather than building from scratch.

1. **Determine context**: Creative/marketing (landing pages, presentations, marketing sites) vs Enterprise/SaaS (dashboards, admin panels, data-heavy interfaces). This choice drives all downstream decisions.

2. **Load relevant references** from `references/`:
   - `typography-color.md` — font choices, color strategy, dark mode (ALWAYS load)
   - `creative.md` — gradients, textures, effects (creative context)
   - `components.md` — card layouts, navigation, contrast hierarchy (ALWAYS load)
   - `animation.md` — motion principles, timing, reduced-motion (when animations needed)
   - `interactions-forms.md` — forms, loading states, scroll behavior (when interactive)
   - `performance-react.md` — React-specific optimizations (React projects only)

3. **Apply the loaded design principles** while building. Key rules:
   - Creative context: distinctive fonts (Satoshi, Space Grotesk, Clash Display), bold color, personality
   - Enterprise context: system fonts / Inter / Geist, gray structure, color for meaning only
   - Always: 4-level contrast hierarchy, proper accessibility, `prefers-reduced-motion` respect
   - Dark mode: borders over shadows, desaturated status colors

4. **After building**, suggest running `visual-qa` skill for screenshot-based design review.
