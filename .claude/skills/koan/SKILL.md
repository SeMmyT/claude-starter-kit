# Koan: Capture a session insight

Use when the user says "/koan", "save this koan", "what did we learn", or when a session produces a moment of genuine insight worth preserving.

A koan is not a summary. It's not a changelog. It's the one thing from this session that you'd tell someone at 2 AM.

## What to capture

- The contradiction or surprise that made the session matter
- The human context: what was the user feeling, what time was it, what were they avoiding
- The technical fact that made it real (not vague — specific numbers, specific tools)
- The question it leaves open

## Format

Write to `docs/koans/YYYY-MM-DD-<slug>.md`. Short. Under 20 lines. No headers. No bullet points. No bold. Just prose.

The first line is the koan itself — one sentence that holds the contradiction.

The rest is context. Enough to remember why it mattered. Not enough to be a blog post.

End with an open question. Koans don't resolve.

## Example

```
A man who didn't sleep built more in one evening than his team builds in a week, and his first thought was whether it would hurt his friend.

Three terminal windows. Two languages. 91 tests. $200. The inbox went from 102 to 40. Nobody wrote any code.

The friend has a kid. The friend is not technical. The friend needs his job. The man built something that could do the friend's job for $2 a day and immediately asked: should I hide this?

The prototype sends customer data through a cloud API. The man pitched local models to his company. Both things are true at the same time.

What do you do when the tool works but the world isn't ready for it?
```

## After writing

1. Commit the koan
2. Update MEMORY.md with a one-line reference under a "Koans" section
3. Tell the user where it lives
