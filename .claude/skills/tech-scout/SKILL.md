---
name: tech-scout
description: >
  Scan the technology landscape before committing to or switching from a
  tool/library/approach. Use when the user says "is there something better",
  "what's state of the art", "alternatives to X", "should I switch", "what
  model should I use", or expresses vague dissatisfaction with a working setup.
  Also trigger when noticing outdated versions or suboptimal configs. Not
  upstream-recon — this is scouting, not contributing.
---

# Tech Scout

**Announce at start:** "Running tech scout for [domain]. I'll check if your
current setup can be fixed first, then scan alternatives."

## When This Triggers

The user describes something that works but has friction. They may not know the
right question to ask. Typical patterns:

- "X sometimes does Y wrong" (misconfiguration or wrong tool?)
- "Is there something faster/better/newer?"
- "What model/library should I use for Z?"
- "I don't know what's out there"
- You notice they're using an old version or a known-suboptimal config

## Arguments

`<what-they-use> [what's-wrong]`

If no arguments, ask: "What tool are you evaluating, and what's bugging you?"

## Procedure

### Phase 1: Fix Before You Switch

Before researching alternatives, check if the current tool solves the problem.
This is the most valuable phase — migration has real cost, config changes don't.

1. **Version check** — are they on the latest? Search for recent releases.
2. **Config audit** — is there a setting, flag, or model variant that fixes it?
3. **Known issues** — search GitHub issues for their exact symptom.

If Phase 1 solves it, say so and stop. Don't pad the report with alternatives
the user doesn't need.

### Phase 2: Map the Landscape

Use `WebSearch` for each query. Run independent searches in parallel.

1. **Domain identification** — name the problem space precisely
   (e.g., "local speech-to-text with multilingual support", not "AI")
2. **Direct competitors** — tools that solve the same problem the same way
3. **Adjacent approaches** — tools that solve it differently
   (e.g., cloud API vs local model, different architecture)
4. **Recency filter** — discard anything with no commits in 12+ months
   unless it's a stable, finished tool (like ffmpeg)

Search patterns that work:
- `"best [domain] [year]" site:reddit.com`
- `"[tool] vs" [year]`
- `"[tool] alternative" [year]`
- `site:news.ycombinator.com [domain] [year]`
- GitHub: `gh search repos "[domain]" --sort stars --limit 10`

### Phase 3: Evaluate Candidates

For each serious candidate (max 5), assess:

| Factor | How to Check |
|--------|-------------|
| **Fitness** | Does it solve the user's specific complaint? |
| **Maturity** | Last release, commit frequency, bus factor |
| **Community** | Stars trend, issues response time, ecosystem |
| **Benchmarks** | Who published them? Self-reported = skepticism |
| **Migration cost** | Drop-in replacement vs rewrite? |
| **Lock-in risk** | Open source? Standard formats? Easy to leave? |

### Phase 4: Deliver the Verdict

Format as a ranked shortlist, not an exhaustive catalog.

```
## Recommendation

**Stay / Switch / Wait**

[One paragraph explaining why, referencing the user's specific pain point]

## Options Ranked

### 1. [Winner] — [one-line pitch]
- Why: [addresses the user's complaint directly]
- Migration: trivial / moderate / rewrite
- Risk: [what could go wrong]

### 2. [Runner-up] — [one-line pitch]
...

### Current Tool Fix (if applicable)
- [Config change or version bump that might solve it without migration]

## Landscape Status
[Mature/stable | Rapidly evolving | Consolidating around X]
```

## Judgment Calls

- **"Better on paper" trap**: A tool with higher benchmarks isn't better if it
  requires GPU hardware the user doesn't have, or a language they don't know.
  Always filter through the user's actual constraints.

- **Benchmark skepticism**: If the benchmark was published by the tool's author,
  note that. Independent benchmarks and community comparisons carry more weight.

- **The 80% rule**: If the current tool solves 80% of the problem and the
  alternative solves 85% but requires a rewrite, recommend staying. The
  improvement must justify the migration cost.

- **Rapidly evolving spaces**: If the landscape changed significantly in the
  last 6 months, flag it. The user might want to wait rather than commit now.

- **Don't recommend what you can't verify**: If you can't find recent community
  usage or benchmarks for a tool, say so. "Looks promising but I can't verify
  adoption" is more useful than a confident recommendation based on a README.

## What This Is NOT

- **Not upstream-recon** — that's for contributing to repos (PRs, issues).
  If the scout reveals a bug in the current tool, suggest upstream-recon as a
  follow-up.
- **Not a tutorial** — don't explain how to set up the winner. Just recommend
  it. The user will ask for setup help if they want it.
- **Not exhaustive** — 3-5 ranked options beats a 20-item list every time.
