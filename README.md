# Claude Code Starter Kit

Plug-and-play setup for Claude Code CLI. Skills, koans (attention system), memory, and MCP — one install.

## Install

```bash
git clone <this-repo>
cd claude-starter-kit
./install.sh
```

That's it. Run `claude` in any project.

## What's Inside

### Skills (25 total)

**Koans — Attention System** (7):
| Skill | Purpose |
|-------|---------|
| `koan-attention` | Stop writing essays for two-word inputs |
| `koan-consent` | Don't bypass safety "just this once" |
| `koan-memory` | Read local files before reaching for external tools |
| `koan-orchestration` | Spawning without control is a seance |
| `koan-peers` | Devices are teammates, not particles |
| `koan-walls` | Probe constraints before engineering around them |
| `koan` | Capture session insights as koans |

**Development Workflow** (10):
| Skill | Purpose |
|-------|---------|
| `writing-plans` | Plan before you code |
| `executing-plans` | Execute plans with review checkpoints |
| `adversarial-planning` | Stress-test plans before committing |
| `test-driven-development` | Red-green-refactor loop |
| `systematic-debugging` | Scientific debugging, not guessing |
| `verification-before-completion` | Evidence before assertions |
| `requesting-code-review` | Verify work meets requirements |
| `finishing-a-development-branch` | Clean merge/PR workflow |
| `design-it-twice` | Generate multiple interface designs |
| `write-a-prd` | Product requirements through interview |

**Tools** (8):
| Skill | Purpose |
|-------|---------|
| `humanizer` | Remove AI writing patterns |
| `tech-scout` | Scan alternatives before committing to a tool |
| `rozvidka` | Multi-probe parallel research |
| `sandwich-protocol` | Self-training mirror (REPEAT/REFLECT) |
| `skill-armor` | Security scan external skills |
| `design-skill` | Production-grade UI generation |
| `prefab` | Search local library before building from scratch |
| `mermaid-diagrams` | Generate diagrams |

### MCP Servers

- **context7** — Documentation lookup for any library/framework

### Memory System

Auto-builds over time. Claude remembers:
- Your role, preferences, expertise
- Feedback on approach (what to do / what to avoid)
- Project context and external references

### Settings

- Bash, WebSearch, WebFetch auto-allowed
- Destructive commands (force push, rm -rf, etc.) require confirmation
- Extended thinking enabled
- High effort level

## Customize

Edit `~/.claude/CLAUDE.md` to add your own:
- Project conventions
- Package manager preferences
- Environment specifics (WSL2, Docker, etc.)
- Team workflows

## Skill Usage

Skills are invoked as slash commands:
```
/writing-plans    — before starting a multi-step task
/systematic-debugging — when hitting a bug
/rozvidka         — when you need multi-angle research
/humanizer        — when editing AI-generated text
/tech-scout       — when evaluating tool choices
```

## Credit

```
Built by SeMmy + Claude
```
