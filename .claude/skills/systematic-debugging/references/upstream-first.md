# Upstream-First Investigation

When a bug originates in a dependency (not your code), follow this order strictly:

1. **CHANGELOG/releases** — Was this fixed in a newer version?
2. **GitHub issues** — Search the exact error message. Someone probably hit this.
3. **Open PRs** — Is there a pending fix you can cherry-pick or vendor?
4. **Docs** — Did the API change? Is there a migration guide?
5. **Source code** — Only as last resort. Never reverse-engineer minified JS when docs exist.

## Why this order matters

Reverse-engineering takes 10x longer than reading a changelog. Multiple sessions burned hours decompiling minified code when the answer was in an upstream PR. The fix was already written — we just didn't look.

## When to break the rule

- Abandoned/unmaintained dependency with no recent activity
- The bug is in your fork/vendored copy
- You've already checked steps 1-4 and found nothing
