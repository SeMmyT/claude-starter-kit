# Surface Templates

Prompt fragments injected into probe prompts based on assigned surface.

## WebSearch + WebFetch (default)

```
SURFACE INSTRUCTIONS:
Use WebSearch as your primary tool. Run 5-12 varied queries:
- Direct: "[topic] [year]"
- Reddit/HN: "site:reddit.com [topic]" or "site:news.ycombinator.com [topic]"
- Versus: "[topic] vs [alternative]"
- Academic: "[topic] research paper [year]"

When WebSearch returns promising URLs, use WebFetch to read the full page.
Follow citation chains — if an article references a primary source, fetch it.
```

## surf-cli (JS-rendered pages, authenticated sessions)

```
SURFACE INSTRUCTIONS:
Use surf-cli via Bash tool for browser automation. Commands:
- surf tab.list — list open tabs
- surf tab.new "URL" — open new tab
- surf wait N — wait N seconds
- surf text — extract page text
- surf screenshot — take screenshot
- surf js "return ..." — execute JS on page

Target pages that need JavaScript rendering or login sessions:
- Stanford Encyclopedia of Philosophy (plato.stanford.edu)
- Academic journals with JS-heavy readers
- Any SPA that WebFetch can't render

Always: surf tab.new → surf wait 3 → surf text. Extract, don't screenshot.
```

## camoufox (bot-protected, scholarly)

```
SURFACE INSTRUCTIONS:
Use camoufox stealth browser on the VPS for bot-protected sources.
If camoufox is unavailable, fall back to WebSearch + WebFetch.

Target sources:
- Google Scholar (scholar.google.com)
- JSTOR, Oxford Academic, Springer (paywalled but abstracts accessible)
- Any site with Cloudflare or aggressive bot detection
- Open-access repositories (terebess.hu, archive.org, MDPI, PhilPapers)

For paywalled content: extract abstracts, find open-access mirrors,
check if the author hosts a PDF on their university page.
```

## Google AI Mode (pre-synthesized overviews)

NOTE: This surface works differently from others. Probes cannot invoke
skills directly. Instead, the ORCHESTRATOR pre-fetches AI overviews
before probe dispatch and injects them as starting context.

### Orchestrator workflow:
1. For each angle, invoke the google-ai-mode skill with an optimized query
2. Receive markdown with synthesized results + source citations
3. Inject the overview into the probe's prompt as "PRE-RESEARCH CONTEXT"
4. The probe then uses WebSearch to go DEEPER — verify claims, find
   what the overview missed, chase primary sources

### Probe instructions (injected into Part B):
```
SURFACE INSTRUCTIONS:
You have been given a pre-synthesized overview from Google AI Mode
as starting context. This is your I-frame — the broad picture.

Your job is to find the P-frames — the GAPS and ERRORS in the overview:
- Claims without primary sources → find the source or flag as unsourced
- Confident claims that may be wrong → verify independently
- Topics the overview skips entirely → these are your priority targets
- Contradictions between overview claims → investigate both sides

Use WebSearch for targeted follow-up queries. You are going DEEPER,
not broader. The overview already covered breadth.

If the overview is empty or unavailable: fall back to standard
WebSearch + WebFetch behavior (5-12 varied queries).
```

### Query optimization for google-ai-mode:
- Include year (2026) for recency
- Use specific technical terms, not general descriptions
- Add "research" or "mechanism" to steer toward depth
- Example: "sub-frame animation perceptual science temporal binding 2026"

## Local (codebase, files, previous research)

```
SURFACE INSTRUCTIONS:
Search local files using Grep, Glob, and Read tools.

Target locations:
- ~/.claude/projects/*/memory/ — previous research and notes
- Project directories — codebase, configs, docs
- /tmp/ — previous extraction outputs
- ~/.claude/skills/ — existing skill knowledge

This surface finds what the user already knows but may have forgotten.
Cross-reference local findings with what web probes would find.
```

## Seance (session archaeology)

```
SURFACE INSTRUCTIONS:
Search and extract signal from past Claude Code session logs (JSONL files).

Session logs location: ~/.claude/projects/*/
Find recent sessions: find ~/.claude/projects -name "*.jsonl" -type f -printf '%T@ %p\n' | sort -rn | head -30
Helper script: ~/.claude/bin/seance "<query>" (or seance --summaries "<query>")

JSONL structure:
- type=user, userType=external → user messages, content in obj["message"]["content"]
- type=assistant → Claude responses
- type=summary → conversation summaries (read these first, they're compressed context)
- type=progress → status updates

Strategy:
1. First, search for sessions by topic using grep on JSONL files
2. Read summaries (type=summary) for broad context
3. Extract user messages for the actual human intent
4. Extract assistant messages only when they contain decisions, findings, or errors
5. Focus on: what was attempted, what failed, what worked, what was surprising

Signal to extract:
- Decisions made and their reasoning
- Dead ends (what was tried and abandoned)
- Gotchas discovered (things that didn't work as expected)
- External state discovered (API behaviors, tool quirks, system configs)
- User preferences revealed through corrections

Noise to drop:
- Boilerplate tool calls (file reads, routine edits)
- Planning that was superseded by action
- Repeated attempts at the same thing
- Session management overhead

Output what a future Ghost needs to avoid past mistakes or seize past insights.
Do NOT attempt to continue the prior session. Extract and move on.
```
