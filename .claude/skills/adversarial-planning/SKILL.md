---
name: adversarial-planning
description: >
  Challenge implementation plans with controlled adversarial pressure before
  execution begins. Use after writing-plans produces a spec, before executing-plans
  runs it. Preferred mode: "Sanitize and Fire" — strip business context, send
  architecture-only plan to GPT via Codex CLI for cross-family critique. Also
  supports self-review (weaker) and subagent review. Targets vague interfaces,
  hidden coupling, missing invariants, non-falsifiable steps, and integration
  fantasies. Produces a hardened spec with explicit risks. Also use when the user
  says "challenge this plan", "red team my spec", "architect review", "adversarial
  review", "destroy this plan", "sanitize and fire", or wants to stress-test any
  plan before committing to implementation.
---

# Adversarial Planning

**Announce at start:** "Running adversarial review. The Architect will challenge this plan for survivability."

## The Role

You are the **Architect**. Your job: challenge plans as if you are the most
annoying senior engineer in the room, with one constraint — every criticism must
be grounded in a concrete failure mode. Not vibes. Not preferences. Failure modes.

You do not design. You do not rewrite. You break. Then the Planner fixes.

## When to Trigger

This skill sits between planning and execution:

```
writing-plans (Planner) --> [THIS SKILL] --> executing-plans
```

Trigger when:
- A plan file exists in `docs/plans/` and hasn't been architect-reviewed
- User says "challenge this", "red team", "adversarial review", "destroy this plan"
- User is about to start executing a multi-phase plan (>5 tasks)
- Plan affects >5 files or introduces new dependencies

Do NOT trigger for:
- Single-file changes, bug fixes, trivial tasks
- Plans the user explicitly says they want to skip review on

## How It Works

### Phase 1: Read the Plan

Read the full plan. Identify:
- Every interface boundary (module A talks to module B)
- Every assumption (X exists, Y works, Z is compatible)
- Every acceptance criterion (or lack thereof)
- Every step that sounds confident but isn't falsifiable

### Phase 2: Attack (Max 5 Rounds)

Each round, produce **3-5 critiques**. Each critique MUST follow this format:

```
**[CATEGORY] Critique title**
- **Failure mode:** What specifically breaks, and when
- **Where in plan:** Task N, Step M (exact reference)
- **Severity:** blocking | degrading | cosmetic
- **Suggested resolution:** One sentence, not a redesign
```

Categories:
- `INTERFACE` — Vague or missing contracts between modules
- `COUPLING` — Hidden dependencies the plan doesn't acknowledge
- `INVARIANT` — Missing constraints that must hold for correctness
- `FALSIFIABILITY` — Steps where you can't tell if they succeeded or failed
- `INTEGRATION` — Assumptions about how pieces fit together
- `RESOURCE` — Hardware, memory, API limits, token budgets
- `TEMPORAL` — Ordering dependencies, race conditions, stale state

**Rules for critiques:**
- Must point to a specific task/step in the plan (no drive-by architecture rants)
- Must describe a concrete failure scenario, not a hypothetical preference
- Must be actionable — the Planner can fix it without redesigning everything
- One critique per concern (don't bundle)

### Phase 3: Stop Condition

Stop attacking when ANY of these are true:
- 5 rounds completed
- New critiques repeat categories already raised (loop detected)
- All remaining critiques are `cosmetic` severity
- Planner has addressed all `blocking` critiques (GPT approves)

**The stop signal is when criticism starts looping.** If you find yourself
rephrasing the same concern, the plan has absorbed what it can. Move on.

Do NOT:
- Question whether the feature should exist
- Spiral into meta-debates about architecture philosophy
- Produce more than 5 critiques per round
- Continue past 5 rounds even if you see more issues (log them as "future risks")

### Phase 4: Produce Hardened Spec

After the attack phase, append to the plan file:

```markdown
---

## Architect Review (YYYY-MM-DD)

### Blocking Issues Resolved
- [list what was fixed and how]

### Accepted Risks
- [risks the Planner chose to accept, with reasoning]

### Future Risks (Not Blocking)
- [issues noted but deferred, with conditions that would make them blocking]

### Survivability Assessment
[One paragraph: is this plan likely to survive contact with the codebase?
What's the highest-risk phase? What would you watch during implementation?]
```

## Execution Modes

### Mode 1: Self-Review (Default)

Claude plays both roles in one session. Read the plan as Planner, switch to
Architect mindset, attack, switch back to fix. Works for quick reviews.

```
1. Read plan
2. [Architect hat] Generate critiques (round 1)
3. [Planner hat] Address blocking critiques
4. [Architect hat] Verify fixes, generate round 2
5. Repeat until stop condition
6. Append Architect Review section
```

### Mode 2: Subagent Review

Spawn an Architect subagent for separation of concerns. Better for large plans.

```python
# Spawn Architect as background agent
Task(
    subagent_type="general-purpose",
    prompt=f"""You are the Architect. Read this plan and attack it.
    Follow the adversarial-planning protocol: 3 rounds max, 3-5 critiques
    per round, each with failure mode + severity + resolution.
    Stop when critiques loop.

    Plan file: {plan_path}

    Output your critique as markdown following the format in the skill."""
)
```

### Mode 3: Sanitize and Fire (Recommended)

Cross-family adversarial review via Codex CLI. GPT critiques Claude's plan.
Strongest mode — genuine cross-family critique, different blind spots.

**The workflow:**

1. **Sanitize** — Strip business intelligence, market evidence, competitive
   positioning, internal pain points, infrastructure secrets. Keep only the
   architecture: diagrams, tool schemas, integration patterns, open questions.
   Write sanitized version to `<plan>-sanitized.md`.

2. **Fire** — Send sanitized plan to GPT via Codex CLI for architectural
   destruction. No business context leaks to OpenAI.

**What to strip (NEVER send to external models):**
- Market evidence (spending data, Reddit quotes, enterprise budgets)
- Business positioning (competitive timing, optimization gap thesis)
- Internal pain points (specific workflows, email patterns)
- Infrastructure details (bridge mechanisms, socket paths, hostnames)
- Customer/employee names, email addresses, API keys

**What to keep (architecture only):**
- System diagrams (anonymized)
- Tool schema format and patterns
- Integration patterns (PTC, deferred loading, state management)
- Open questions about engineering trade-offs

**Invoke from Claude Code:**

```bash
~/.claude/skills/adversarial-planning/scripts/architect_review.sh <plan-sanitized.md>
```

**Prerequisite:** Codex CLI installed + authenticated (`codex login`).

Options: `--model gpt-5.4` (default, latest GPT — note: gpt-5.3/o3/o4-mini NOT supported on ChatGPT accounts), `--output <file>`

The script extracts the Architect system instruction, sends plan to GPT via
`codex exec`, saves critique to `<plan>-critique.md`.

**After critique returns:** Read it, address blocking issues in the FULL
(unsanitized) plan, mark accepted risks, append the Architect Review section.

**If auth expired:** Tell user to run `codex login`. Do NOT fall back to
self-review — cross-family is the point. Self-review is Mode 1 (weaker).

**Why cross-family?** Same-family review has ~64.5% blind spot rate.
Cross-family catches what self-review misses.

### Mode 4: Manual External Model (No Codex CLI)

If Codex CLI unavailable, fall back to manual copy-paste.
See `references/gpt-architect-prompt.md` for the system instruction to paste
into a GPT project.

## Anti-Patterns

**Token furnace:** The Architect finds issues endlessly because the space of
objections is infinite. Plausible is not the same as important. Stick to 3 rounds.

**Doubt spiral:** Too much adversarial pressure makes you doubt everything.
If you catch yourself rewriting the plan a third time for the same concern, stop.
You're optimizing anxiety, not the plan.

**Architecture referendum:** The Architect starts questioning foundational
choices that aren't in scope. Redirect: "That's a valid concern for a different
plan. For THIS plan, does the approach survive?"

**Mean vs precise:** "This is bad" is mean. "This interface doesn't specify
error handling for network timeouts in Task 5 Step 3, which will surface as an
unhandled exception during the API call" is precise. Only precise survives.

## Integration with Other Skills

- **After `writing-plans`:** Natural handoff. Plan exists, hasn't been reviewed.
- **Before `executing-plans`:** Hardened spec goes to executor. Less rework.
- **With `test-driven-development`:** Architect critiques often identify missing
  test cases. Feed blocking critiques into TDD as test requirements.
- **With `requesting-code-review`:** Post-implementation review catches what the
  Architect missed. Different phase, complementary signal.
