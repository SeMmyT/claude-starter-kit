#!/usr/bin/env bash
# architect_review.sh — Sanitize and Fire: adversarial plan review via Codex CLI
#
# Cross-family critique: GPT destroys Claude's plan. Different blind spots,
# genuine adversarial pressure. Same-family review has ~64.5% blind spot rate.
#
# Usage:
#   ./architect_review.sh <plan-file> [--model MODEL] [--output FILE]
#
# IMPORTANT: The plan file should be SANITIZED before firing.
# Strip business intelligence, market evidence, infrastructure secrets.
# Keep only architecture: diagrams, schemas, integration patterns, open questions.
# See SKILL.md "Sanitize and Fire" section for the full checklist.
#
# Requires: codex CLI authenticated (run `codex login` if expired)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ARCHITECT_PROMPT="$SCRIPT_DIR/../references/gpt-architect-prompt.md"

# Defaults
MODEL="gpt-5.4"
OUTPUT=""
PLAN_FILE=""

# Parse args
while [[ $# -gt 0 ]]; do
    case "$1" in
        --model|-m) MODEL="$2"; shift 2 ;;
        --output|-o) OUTPUT="$2"; shift 2 ;;
        -h|--help)
            echo "Usage: architect_review.sh <plan-file> [--model MODEL] [--output FILE]"
            echo ""
            echo "Sanitize and Fire: adversarial plan review via Codex CLI."
            echo "Sends sanitized plan to GPT for cross-family architectural critique."
            echo ""
            echo "Options:"
            echo "  --model, -m MODEL   GPT model (default: gpt-5.4)"
            echo "  --output, -o FILE   Save critique to file (default: <plan>-critique.md)"
            echo ""
            echo "Requires: codex CLI authenticated (codex login)"
            echo ""
            echo "REMINDER: Sanitize the plan first! Strip business context, keep architecture only."
            exit 0
            ;;
        *) PLAN_FILE="$1"; shift ;;
    esac
done

if [ -z "$PLAN_FILE" ]; then
    echo "ERROR: No plan file specified." >&2
    echo "Usage: architect_review.sh <plan-file> [--model MODEL] [--output FILE]" >&2
    exit 1
fi

if [ ! -f "$PLAN_FILE" ]; then
    echo "ERROR: Plan file not found: $PLAN_FILE" >&2
    exit 1
fi

# Check codex is available
if ! command -v codex &>/dev/null; then
    echo "ERROR: codex CLI not found. Install: pnpm add -g @openai/codex" >&2
    exit 1
fi

# Default output path
if [ -z "$OUTPUT" ]; then
    OUTPUT="${PLAN_FILE%.md}-critique.md"
fi

# Extract system instruction from the reference file (between ``` markers)
SYSTEM_INSTRUCTION=$(sed -n '/^```$/,/^```$/p' "$ARCHITECT_PROMPT" | sed '1d;$d')

if [ -z "$SYSTEM_INSTRUCTION" ]; then
    echo "ERROR: Could not extract system instruction from $ARCHITECT_PROMPT" >&2
    exit 1
fi

PLAN_CONTENT=$(cat "$PLAN_FILE")

echo "=== Sanitize and Fire: Adversarial Plan Review ==="
echo "Plan:   $PLAN_FILE"
echo "Model:  $MODEL"
echo "Output: $OUTPUT"
echo ""
echo "Sending to GPT Architect via Codex CLI..."
echo ""

# Build the full prompt: system instruction + plan content
FULL_PROMPT="$SYSTEM_INSTRUCTION

---

# Plan to Review

$PLAN_CONTENT"

# Run codex exec with the plan as input
# --skip-git-repo-check: reviewing a plan file, not a repo
# -s read-only: no file writes needed, pure text review
codex exec \
    -m "$MODEL" \
    -c 'model_reasoning_effort="high"' \
    -s read-only \
    --skip-git-repo-check \
    -o "$OUTPUT" \
    "$FULL_PROMPT"

echo ""
echo "=== Critique saved to: $OUTPUT ==="
echo ""

# Show summary if output exists
if [ -f "$OUTPUT" ]; then
    echo "--- Preview (first 50 lines) ---"
    head -50 "$OUTPUT"
    echo ""
    echo "--- Full critique: $OUTPUT ---"
fi
