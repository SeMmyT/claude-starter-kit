---
name: writing-plans
status: BUILT
description: Use when you have a spec or requirements for a multi-step task, before touching code
---

# Writing Plans

## Overview

Write comprehensive implementation plans assuming the engineer has zero context for our codebase and questionable taste. Document everything they need to know: which files to touch for each task, code, testing, docs they might need to check, how to test it. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD. Frequent commits.

Assume they are a skilled developer, but know almost nothing about our toolset or problem domain. Assume they don't know good test design very well.

**Announce at start:** "I'm using the writing-plans skill to create the implementation plan."

**Context:** This should be run in a dedicated worktree (created by brainstorming skill).

**Save plans to:** `docs/plans/YYYY-MM-DD-<feature-name>.md`

## Prefab Check (before planning)

Before writing the plan, check the local prefab library for existing modules that could save work:

```bash
bash ~/.claude/prefab-library/prefab-cli.sh search <relevant-keyword>
```

If a matching prefab exists, add a task step to instantiate it instead of building from scratch. Reference the prefab name and version in the plan. Prefabs are at `~/.claude/prefab-library/prefabs/`.

## Risk Triage (before planning)

Classify the task's structural risk before writing the plan. This determines plan depth.

| Risk | Profile | When | Plan depth |
|------|---------|------|------------|
| TRIVIAL | `micro` | Single file, no project imports, <60 LOC | Skip plan — just do it |
| LOW | `leaf` | Self-contained addition, no existing files touched | Lightweight plan, 1-2 tasks |
| MEDIUM | `feature` | Touches 2+ existing files, new module **(default)** | Full plan with TDD |
| HIGH | `architectural` | New layer, cross-cutting concern, others will depend on it | Full plan + adversarial review |
| DEBT | `refactor` | Debt reduction only, no new features | Full plan, scope-locked to debt |

**Ambiguous? Round up.** A task that could be LOW or MEDIUM is MEDIUM.

For MEDIUM+, before writing the plan, answer:
1. How many existing files does this touch?
2. Does this introduce a new abstraction others depend on?
3. Is this purely additive, or does it change existing behavior?
4. Any cross-cutting concerns (auth, logging, config, errors)?

For HIGH tasks, also require a **staged plan**:
```
Stage 1 — Core:     [target files only]
Stage 2 — Direct:   [files directly importing/depending on target]
Stage 3 — Indirect: [files depending on Stage 2]
Stage 4 — Config:   [build config, aliases, docs]
```
Each stage gets its own verification before proceeding to the next.

## Bite-Sized Task Granularity

**Each step is one action (2-5 minutes):**
- "Write the failing test" - step
- "Run it to make sure it fails" - step
- "Implement the minimal code to make the test pass" - step
- "Run the tests and make sure they pass" - step
- "Commit" - step

## Plan Document Header

**Every plan MUST start with this header:**

```markdown
# [Feature Name] Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task.

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

---
```

## Task Structure

```markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py:123-145`
- Test: `tests/exact/path/to/test.py`

**Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

**Step 3: Write minimal implementation**

```python
def function(input):
    return expected
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
```

## Remember
- Exact file paths always
- Complete code in plan (not "add validation")
- Exact commands with expected output
- Reference relevant skills with @ syntax
- DRY, YAGNI, TDD, frequent commits

## Execution Handoff

After saving the plan, immediately begin subagent-driven execution:
- Stay in this session
- Dispatch fresh subagent per task, review between tasks, fast iteration
- Do NOT ask the user which execution approach — always start working
