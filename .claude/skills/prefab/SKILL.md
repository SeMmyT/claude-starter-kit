---
name: prefab
status: BUILT
description: Search and use the local prefab library before building from scratch. Use when the user asks to add a component, module, or pattern that might already exist as a prefab. Also trigger on "prefab", "from library", "use module", "check prefabs".
---

# Prefab System

Local marketplace of versioned, copy-and-own building blocks. Before generating code from scratch, check if a proven prefab exists.

## When To Use

Trigger when:
- User asks to add a sidebar, settings panel, checkout flow, carousel, or any common UI pattern
- User says "prefab", "from library", "use module", "check prefabs", "do we have a..."
- Planning a feature that might overlap with existing prefab library content
- The prefab-suggest Stop hook flags module-worthy code

Do NOT trigger for: unique business logic, project-specific integrations, trivial code.

## Procedure

1. **Search the library** using the CLI helper:
   ```bash
   bash ~/.claude/prefab-library/prefab-cli.sh list              # all prefabs
   bash ~/.claude/prefab-library/prefab-cli.sh search <query>     # search by name/tag/description
   bash ~/.claude/prefab-library/prefab-cli.sh show <Name>        # show manifest details
   bash ~/.claude/prefab-library/prefab-cli.sh list --category design  # filter by category
   bash ~/.claude/prefab-library/prefab-cli.sh list --ecosystem rust-lib  # filter by ecosystem
   ```

2. **If a match is found**, show the user:
   - Prefab name, version, description
   - Category (design/work/bridge)
   - Ecosystem compatibility
   - Modules available (can use subset)
   - Dependencies and context requirements
   - Install notes

3. **If user wants to use it**, instantiate:
   - Copy files from `~/.claude/prefab-library/prefabs/<Name>@<version>/files/` into the target project
   - Preserve the directory structure
   - Apply any necessary import path adjustments
   - Follow install_notes from the manifest
   - Note: prefabs are copy-and-own — customize freely after copying

4. **If no match**, proceed with normal code generation.

## Library Structure

```
~/.claude/prefab-library/
├── index.json              # Catalog of all prefabs
├── prefab-cli.sh           # Search/list CLI
└── prefabs/
    └── Name@version/
        ├── prefab.json     # Manifest
        └── files/          # Source files (copy these)
```

## Categories

- **design**: UI components that get skinned/branded (hero sections, carousels, settings panels)
- **work**: Logic modules that get configured (crypto, fetch wrappers, state stores, audio pipelines)
- **bridge**: Both logic and UI (useSettings + SettingsPanel, useCheckoutForm + CheckoutSteps)

## Ecosystems

- `react-tailwind` — React + Tailwind CSS
- `nextjs-tailwind` — Next.js + Tailwind
- `typescript-lib` — Framework-agnostic TypeScript
- `typescript-node` — Node.js TypeScript (server/CLI)
- `rust-lib` — Rust library modules
- `rust-image` — Rust image processing
- `rust-audio` — Rust audio processing
- `rust-platform` — Rust cross-platform utilities

## Key Principle

> The best code is code you don't have to write. The second-best is code you've already written and proven.

Check the library first. Generate only what's truly unique.
