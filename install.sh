#!/usr/bin/env bash
# Claude Code Starter Kit — Plug-and-play installer
# Copies skills, koans, memory system, and config to ~/.claude/
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CLAUDE_DIR="$HOME/.claude"
KIT_CLAUDE="$SCRIPT_DIR/.claude"

echo "=== Claude Code Starter Kit ==="
echo ""

# Safety: back up existing config
if [ -d "$CLAUDE_DIR/skills" ] && [ "$(ls -A "$CLAUDE_DIR/skills" 2>/dev/null)" ]; then
  echo "Found existing skills in $CLAUDE_DIR/skills/"
  echo "Backing up to $CLAUDE_DIR/skills.bak.$(date +%s)/"
  cp -r "$CLAUDE_DIR/skills" "$CLAUDE_DIR/skills.bak.$(date +%s)"
fi

# Create dirs
mkdir -p "$CLAUDE_DIR/skills" "$CLAUDE_DIR/memory"

# Copy skills (won't overwrite existing ones)
echo ""
echo "Installing skills..."
for skill_dir in "$KIT_CLAUDE/skills"/*/; do
  skill_name="$(basename "$skill_dir")"
  dest="$CLAUDE_DIR/skills/$skill_name"
  if [ -d "$dest" ]; then
    echo "  SKIP: $skill_name (already exists)"
  else
    cp -r "$skill_dir" "$dest"
    echo "  OK:   $skill_name"
  fi
done

# CLAUDE.md — only install if none exists
echo ""
if [ ! -f "$CLAUDE_DIR/CLAUDE.md" ]; then
  cp "$KIT_CLAUDE/CLAUDE.md" "$CLAUDE_DIR/CLAUDE.md"
  echo "Installed CLAUDE.md"
else
  echo "CLAUDE.md already exists — not overwriting"
  echo "  Starter CLAUDE.md saved to $CLAUDE_DIR/CLAUDE.starter.md for reference"
  cp "$KIT_CLAUDE/CLAUDE.md" "$CLAUDE_DIR/CLAUDE.starter.md"
fi

# settings.json — only install if none exists
if [ ! -f "$CLAUDE_DIR/settings.json" ]; then
  cp "$KIT_CLAUDE/settings.json" "$CLAUDE_DIR/settings.json"
  echo "Installed settings.json"
else
  echo "settings.json already exists — not overwriting"
  echo "  Starter settings saved to $CLAUDE_DIR/settings.starter.json for reference"
  cp "$KIT_CLAUDE/settings.json" "$CLAUDE_DIR/settings.starter.json"
fi

# MCP config — only install if none exists
if [ ! -f "$CLAUDE_DIR/.mcp.json" ]; then
  cp "$KIT_CLAUDE/.mcp.json" "$CLAUDE_DIR/.mcp.json"
  echo "Installed .mcp.json (context7 docs server)"
else
  echo ".mcp.json already exists — not overwriting"
  echo "  Starter MCP config saved to $CLAUDE_DIR/mcp.starter.json for reference"
  cp "$KIT_CLAUDE/.mcp.json" "$CLAUDE_DIR/mcp.starter.json"
fi

# Memory bootstrap
if [ ! -f "$CLAUDE_DIR/memory/MEMORY.md" ]; then
  mkdir -p "$CLAUDE_DIR/memory"
  cp "$KIT_CLAUDE/memory/MEMORY.md" "$CLAUDE_DIR/memory/MEMORY.md"
  echo "Installed memory system"
else
  echo "Memory system already exists"
fi

echo ""
echo "=== Done ==="
echo ""
echo "What's installed:"
echo "  - 25 skills (6 koans + 18 development workflows + 1 koan capture)"
echo "  - CLAUDE.md with attention gates and coding conventions"
echo "  - settings.json with sensible permissions"
echo "  - .mcp.json with context7 docs server"
echo "  - Memory system bootstrapped"
echo ""
echo "Next steps:"
echo "  1. Run 'claude' in any project directory"
echo "  2. Skills are auto-discovered — use /writing-plans, /systematic-debugging, etc."
echo "  3. The koans load automatically at session start"
echo "  4. Memory builds up over time as you work"
echo ""
echo "Customize:"
echo "  - Edit ~/.claude/CLAUDE.md to add your own conventions"
echo "  - Edit ~/.claude/settings.json to adjust permissions"
echo "  - Add more MCP servers to ~/.claude/.mcp.json"
