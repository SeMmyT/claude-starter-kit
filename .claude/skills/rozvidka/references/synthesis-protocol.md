# Synthesis Protocol

How to merge probe outputs into a unified document.

## Incremental Synthesis (as probes land)

As each probe completes:

1. Read the **Unique Finding** section first — this is the probe's singular contribution
2. Extract it and narrate to user in 2-3 sentences
3. Flag any **Contradictions** against previously landed probes
4. If the user steers based on partial results, note the steering for final synthesis

Do NOT wait for all probes. The user stays engaged through incremental narration.

## Final Synthesis (when enough probes are home)

Trigger: >50% of probes complete, OR all probes complete.

### Step 1: Deduplicate

Facts that appear in 2+ probes → keep the version with:
- Best source attribution (primary > secondary > tertiary)
- Most specific detail
- Most precise language

Delete the redundant versions. The synthesis should contain each fact ONCE.

### Step 2: Triangulate

Where probes disagree:
- Quote both positions with their sources
- Note which has stronger evidence
- Do NOT resolve the disagreement — present it honestly
- Mark with "[DISPUTED]" in the synthesis

### Step 3: Gap Check

Read the original question. For each sub-question:
- Is it answered by at least one probe?
- If not: dispatch a targeted follow-up probe (single, focused)
- If yes but thinly: note confidence level

### Step 4: Structure by Insight

The synthesis document should be structured by WHAT WAS LEARNED, not by
which probe found it. The reader should not know or care that multiple agents
produced the document. It should read like one mind wrote it.

Suggested structure:
1. **Definition** — what the thing is (etymology, formal definition)
2. **Mechanism** — how it works (process, components, dynamics)
3. **History** — how it developed (origin, transmission, evolution)
4. **Debate** — where experts disagree (schools of thought, critiques)
5. **Application** — how it's used today (legitimate, diluted, misused)
6. **Litmus Test** — how to tell the real thing from imitations
7. **Sources** — consolidated, deduplicated bibliography

### Step 5: Save

Write to a meaningful location:
- Research output: `memory/[topic].md`
- Update MEMORY.md with a link
- If the research supports a decision, note the decision implications

## Quality Signals

A good synthesis:
- Has no probe seams visible (reads as one voice)
- Contains no unsourced claims
- Marks disputed claims explicitly
- Includes the "unique finding" from every successful probe
- Is shorter than the sum of its probes (compression, not concatenation)

A bad synthesis:
- Reads like a collage of probe outputs
- Buries contradictions
- Omits a probe's unique contribution
- Is longer than necessary (failed to deduplicate)
