---
name: rozvidka
description: >
  Parallel multi-probe research protocol. Three guaranteed orthogonal probes
  (Mechanism/Context/Cracks) with surface-aware dispatch. Full mode scales to
  5-8 probes. Siege mode spawns full research agents per entity. Unified
  successor to both Rozvidka and Indra's Net.
  Use when the user needs multi-perspective research. Also trigger on "rozvidka",
  "indra", "reconnaissance", "send scouts", "quick research", "3-angle",
  "deep dive", "multi-probe", "povna", "full research", "siege", "obloga",
  "investigate from all sides", or any question that needs more than a single search.
---

# Rozvidka — Reconnaissance Protocol

**Announce at start:** "Rozvidka on: [question]"

Three scouts, three angles, surface-aware dispatch, one synthesis.

## Three Modes

| Mode | Probes | When | Cost |
|------|--------|------|------|
| **Quick** | 3 probes | Default. Most questions. | ~50-100K tokens, 2-5 min |
| **Full** | 5-8 probes | Complex, multi-domain, high stakes | ~100-300K tokens, 5-15 min |
| **Siege** | 3-6 full agents | Multi-entity deep investigation | ~200-600K tokens, 10-30 min |

Default to Quick. Only escalate to Full when:
- The question spans 4+ distinct disciplines
- The user explicitly asks for depth
- Quick results reveal an unexpected rabbit hole worth chasing

Escalate to Siege when:
- The question decomposes by **entity/player**, not by angle
- Each facet needs its OWN deep web research with source-chain following
- The user says "siege", "obloga", "investigate from all sides", or "send Ghosts"
- You'd otherwise tell the user to run 4 separate sessions

## The Three Mandatory Angles

Every Quick has exactly three scouts:

### 1. Mechanism — "How does it work?"
The technical probe. Structure, components, implementation, mechanics.
*What would an engineer say?*

### 2. Context — "Why does it matter?"
The meaning probe. Purpose, history, human context, ecosystem, motivation.
*What would a historian or product thinker say?*

### 3. Cracks — "Where does it break?"
The adversarial probe. Failures, critiques, edge cases, limitations, risks.
*What would a skeptic say?*

These three are always orthogonal. Always produce collisions. This is the
minimum viable reconnaissance — the point where probes start arguing with
each other and the argument reveals truth.

## Surfaces

Each scout gets assigned a **surface** — the tool layer it uses to find information.
Not every probe needs the same surface. Match the surface to what the angle needs.

### Available Surfaces

| Surface | Best For | Tools |
|---------|----------|-------|
| **WebSearch** | Default. News, docs, forums, papers | WebSearch + WebFetch |
| **surf-cli** | JS-rendered pages, authenticated sessions, SPAs | Bash(surf ...) |
| **camoufox** | Bot-protected sources, scholarly paywalls | camoufox stealth browser |
| **Local** | Codebase, previous research, memory files | Grep, Glob, Read |
| **Seance** | Past session insights, prior research, dead ends | Session JSONL parsing |

See `references/surface-templates.md` for prompt fragments injected per surface.

### Surface Matrix

For Quick mode, default all three to WebSearch unless a specific angle clearly
benefits from a different surface:

```
              WebSearch   surf-cli   camoufox   Local   Seance
Mechanism        X
Context          X
Cracks           X
```

For Full mode, assign surfaces strategically — some angles may benefit from
non-default surfaces:

```
              WebSearch   surf-cli   camoufox   Local   Seance
Mechanism        X                                X
Context          X                     X
Cracks           X
Ecosystem        X
Precedent                              X
Prior Art                                                 X
```

Only use a surface if it reaches something the others can't. Don't do surface tourism.

## Arguments

`<question>` — the research question
`[mode]` — optional: "quick" (default), "full", "siege", or an **alias** (see below)

If no question provided, ask: "What are we scouting?"

## Aliases — Shorthand Dispatch Notation

Format: **`i<P>p<S>s`** where P = parallel probes per round, S = sequential rounds.
Total probes = P × S. No separate total field — the math IS the spec.

### Grammar

```
i<parallel>p<sequential>s
│ │         │
│ │         └─ sequential rounds (each round waits for prior round's synthesis)
│ └─ probes launched in parallel per round
└─ "indra" prefix
```

### Presets

| Alias | Parallel | Rounds | Total | Maps To |
|-------|----------|--------|-------|---------|
| `i3p1s` | 3 | 1 | 3 | Quick (standard rozvidka) |
| `i6p1s` | 6 | 1 | 6 | Full |
| `i6p2s` | 6 | 2 | 12 | Full + depth pass |
| `i8p4s` | 8 | 4 | 32 | Deep-32 |
| `i10p5s` | 10 | 5 | 50 | Siege-50 |
| `i4p2s` | 4 | 2 | 8 | Focused depth |
| `i16p2s` | 16 | 2 | 32 | Wide and shallow |
| `i4p3s` | 4 | 3 | 12 | Narrow and deep |

### Sequential Round Mechanics

When S > 1, rounds are **chained** — each round's synthesis feeds into the next:

1. **Round 1** dispatches P probes in parallel, synthesizes findings
2. **Round 2** receives Round 1 synthesis as context. Probes are DIFFERENT —
   they target gaps, contradictions, and deeper layers revealed by Round 1
3. **Round N** receives cumulative synthesis. Each round drills deeper.

The sequential dimension adds **depth**. The parallel dimension adds **breadth**.
`i16p2s` = very wide, two passes. `i4p8s` = narrow, eight passes deep.

### Round Prompt Injection

For rounds > 1, inject into each probe's Part B:

```
PRIOR ROUNDS SYNTHESIS:
[cumulative synthesis from all prior rounds]

YOUR MISSION THIS ROUND: Go DEEPER than the above. Find what the prior
rounds missed, got wrong, or oversimplified. Do NOT repeat known findings.
```

### Invocation Examples

```
/rozvidka i8p4s "Ukraine financial sphere vs NL/DK/CH/PL"
/rozvidka i3p1s "Is WebSocket right for agent mesh?"     # same as quick
/rozvidka i10p5s "Post-Soviet economic divergence"        # 50-probe deep dive
/rozvidka i4p2s "Why does cpal fail on WSL2?"             # focused depth
```

### Alias in Natural Language

Users may write aliases inline without the slash command:
- "indra 328p4s" → parse as i8p4s (32 total, 8 parallel, 4 sequential)
- "indra-32, 8 probes sequentially 4 times" → i8p4s
- "i3210p5s" → i10p5s (10 parallel, 5 sequential = 50 total)

When the stated total doesn't match P×S, trust P×S. The total is cosmetic.

## Procedure

### Phase 1: Frame (30 seconds)

State the question and the angles with their surfaces:

```
## Rozvidka: [question]

Scouts:
1. Mechanism — [what the technical probe will investigate] [via WebSearch]
2. Context — [what the meaning probe will investigate] [via WebSearch]
3. Cracks — [what the adversarial probe will investigate] [via WebSearch]

Dispatching.
```

For Quick: NO user approval needed. The three angles are always the same
structure — just dispatch. Speed is the point.

For Full: Present the expanded angles (3-8) with surfaces and ask for confirmation.

### Phase 2: Build Probe Prompts

For each probe, assemble the prompt from four parts:

#### Part A: Role Seed

```
You are a scout — a focused research agent dispatched as part of a
parallel investigation. You have ONE angle and ONE surface. Go deep, not wide.
```

#### Part B: Mission

```
QUESTION: [the full research question]
ANGLE: [Mechanism / Context / Cracks / custom]
FOCUS: [specific aspect for this angle]
NEGATIVE: Do NOT cover [list of other probes' angles]. Other scouts handle those.
```

#### Part C: Surface Instructions

Inject the relevant section from `references/surface-templates.md`.

#### Part D: Output Format

```
Your response MUST follow this structure:
# [ANGLE]: [2-3 word title]
## Unique Finding — the ONE thing only this probe would find
## Detailed Findings — with subtopics and inline sources
## Contradictions or Surprises
## Confidence Assessment (high/medium/low per claim)
## Sources (numbered, with URLs)
```

### Phase 3: Dispatch

Spawn ALL probes in a SINGLE message using parallel Agent calls:

```
Agent(
    subagent_type="indra-probe",  # or "general-purpose" if unavailable
    description="Scout: [angle] — [question]",
    prompt=[assembled Parts A+B+C+D],
    model="sonnet",
    run_in_background=true,
    name="scout-[angle-slug]"
)
```

**Critical: all probes launch simultaneously.** Do not wait between dispatches.

**Agent type fallback:** If `indra-probe` is not available, use `general-purpose`
and inject the probe instructions (Parts A-D) directly into the prompt.

### Phase 4: Incremental Narration

As each probe lands:

1. Read the **Unique Finding** section — narrate to user in 2-3 sentences
2. Flag any **Contradictions** against previously landed probes
3. Update a running status table:

```
| Scout | Surface | Status | Key Finding |
|-------|---------|--------|-------------|
| Mechanism | WebSearch | Done | [1 sentence] |
| Context | WebSearch | Running | — |
| Cracks | camoufox | Failed | CAPTCHA |
```

**If user steers based on partial results:** Note the steering. It shapes synthesis.

### Phase 5: Synthesis

Trigger when >50% of probes are complete, or all are home.

Follow `references/synthesis-protocol.md` exactly:

1. **Collisions first** — where do the probes disagree? This is the gold.
   Present both sides with sources. Do NOT resolve — expose.

2. **Deduplicate** — facts in 2+ probes → keep best-sourced version.

3. **Gap check** — does the original question have blind spots? If yes
   and mode is Quick: note the gap, suggest Full or a follow-up.
   If mode is Full: dispatch a targeted single scout.

4. **Write** — one document, structured by INSIGHT not by probe:
   - What it is → How it works → Why it matters → Where it cracks → Sources

5. **Save** — `memory/[topic-slug].md`, update MEMORY.md with link.

The synthesis reads as one mind. No probe seams. Shorter than the sum
of its scouts.

## Full Mode

When escalating to Full, add angles beyond the mandatory three.
The additional angles should be DOMAIN-SPECIFIC, not generic:

```
Mandatory:
1. Mechanism — [technical]
2. Context — [meaning]
3. Cracks — [adversarial]

Additional (pick 2-5 based on question):
4. [Domain-specific angle] — e.g., "ecosystem & alternatives"
5. [Domain-specific angle] — e.g., "historical precedent"
6. [Domain-specific angle] — e.g., "competing implementations"
```

More than 8 angles = split into separate runs.

## Siege Mode

When the question splits by **entity** (companies, people, systems, nations)
rather than by angle. Each entity gets a full research agent, not a lightweight probe.

**Origin:** The AI Race investigation (2026-02-23) — 4 parallel agents each spent
30+ minutes deep-diving Apple, Google, Microsoft, OpenAI.

### When to Use

- Question decomposes naturally by ENTITY: "Why did X, Y, Z each fail at W?"
- Each entity needs 10+ web searches and source-chain following
- The real finding is the PATTERN ACROSS entities, not any single one
- You'd otherwise need 3-6 separate sessions

### Phase 1: Decompose by Entity

```
## Siege: [meta-question]

Flanks:
1. [Entity A] — [what this agent will investigate]
2. [Entity B] — [what this agent will investigate]
3. [Entity C] — [what this agent will investigate]

Each agent runs independent deep research. Synthesis finds the cross-cutting pattern.
Dispatching.
```

### Phase 2: Dispatch Full Agents

```
Agent(
    subagent_type="general-purpose",
    description="Siege: [entity] — [meta-question]",
    prompt=[assembled agent prompt],
    model="sonnet",
    run_in_background=true,
    name="siege-[entity-slug]"
)
```

#### Agent Prompt Template

```
You are a research agent in a siege — a parallel multi-entity investigation.
You have ONE entity to investigate deeply. Other agents handle other entities.

META-QUESTION: [the overarching question]
YOUR ENTITY: [this agent's assigned entity]
OTHER ENTITIES (DO NOT COVER): [list of other entities]

RESEARCH DEPTH:
- Run 10-20 varied web searches across news, forums, primary sources
- Follow citation chains — when an article references a report, find the report
- Look for: key data points, timelines, personnel moves, structural causes
- Prioritize recent sources (2025-2026) but include historical context

OUTPUT FORMAT:
# [ENTITY]: [2-5 word thesis]
## Core Thesis — one sentence answering the meta-question for this entity
## Key Data Points — numbered, with sources
## Structural Analysis — WHY, not just WHAT
## Timeline of Critical Events
## Irony/Contradiction — what's counterintuitive about this story
## Sources (numbered, with URLs)

Write as if explaining to a sharp journalist who's never heard of this story.
```

### Phase 3: Synthesis Across Entities

1. **Cross-cutting pattern** — what structural force affected ALL entities?
2. **Cascade** — how do the entities connect?
3. **Irony layer** — each entity's contradiction, revealing the meta-irony
4. **Current state** — who's actually winning and why
5. **Save** — `memory/[topic-slug].md`, structured by INSIGHT not by entity.

### Resilience

- Any agent can fail. Synthesize with remaining.
- If 50%+ fail → stop and report.
- 3-6 entities optimal. More than 6 → split into two runs.

## Resilience

- Any scout can fail. Protocol continues with remaining.
- If 2/3 fail in Quick → stop and report. Something systemic.
- If >50% fail on the same surface → surface is down. Don't retry.
- Never block on a single scout. Synthesize what you have.

## Cost Awareness

Each probe: ~15-50K tokens, 2-8 minutes.
Full protocol (4-8 probes): 100-300K tokens, 5-15 minutes.
Siege (3-6 agents): 200-600K tokens, 10-30 minutes.

If the question can be answered by 2-3 direct searches, just do those instead.

## Model Selection

- **sonnet** (default): Fast scouts, good for most questions.
- **opus**: When the question requires deep reasoning or multi-source triangulation.
- **haiku**: Supplementary scouts in Full mode for quick data points.

## Integration

- **After synthesis:** If research supports a decision → `tech-scout` or `writing-plans`
- **With adversarial-planning:** Feed synthesis to Architect for stress-testing
- **With tempest-double:** For probes needing browser access, dispatch with surf-cli
- **Upgrade path:** Quick → Full (more probes) → Siege (full agents per entity)

## Anti-Patterns

**Ceremony creep:** Asking for approval on a Quick. Just dispatch.
The three angles are fixed — there's nothing to approve.

**Angle inflation:** Adding probes "just in case." Each additional probe
past 3 must justify itself by covering something the mandatory three
structurally cannot reach.

**Surface tourism:** Using every surface just because you can. Only use a surface
if it reaches something the others can't.

**Synthesis by collage:** Pasting scout outputs together. The synthesis must be
shorter than the sum of its scouts and structured by insight, not by probe.

**Resolving collisions:** When scouts disagree, present both sides. Do NOT
pick a winner. The collision IS the finding.

## Examples

```
/rozvidka "Is WebSocket the right choice for local agent mesh communication?"

## Rozvidka: WebSocket for local agent mesh

Scouts:
1. Mechanism — WebSocket protocol mechanics, alternatives (ZeroMQ, gRPC, nng, Unix sockets) [via WebSearch]
2. Context — Why real-time bidirectional matters for agent coordination, latency requirements [via WebSearch]
3. Cracks — Failure modes, reconnection storms, backpressure, security surface [via WebSearch]

Dispatching.
```

```
/rozvidka full "Android hand tracking to desktop control"

## Rozvidka (Full): Android hand tracking → desktop control

Scouts:
1. Mechanism — Hand pose models (MediaPipe, MoveNet), on-device vs streaming [via WebSearch]
2. Context — Why phone-as-controller, existing products, user expectations [via WebSearch]
3. Cracks — Latency, occlusion, lighting, model accuracy limits [via WebSearch]
4. Ecosystem — Android sensor APIs, gyro/accel fusion, camera access patterns [via WebSearch]
5. Transport — Phone-to-PC streaming protocols, WebSocket vs USB vs WiFi Direct [via WebSearch]
6. Injection — Windows input APIs (SendInput, uiautomation), virtual HID devices [via Local + WebSearch]

Dispatch? Or adjust angles/surfaces?
```

```
/rozvidka siege "Why is every major tech company losing the AI race?"

## Siege: The AI Race

Flanks:
1. Apple — Why did the iPhone company fail at AI?
2. Google — Why did the Transformer inventors almost lose?
3. Microsoft — Why did $13B in OpenAI not buy a product?
4. OpenAI — Why did the frontrunner start bleeding?

Dispatching 4 agents.
```
