---
name: test-driven-development
description: >
  Test-driven development with red-green-refactor loop. Use when implementing features,
  fixing bugs, or refactoring — before writing implementation code. Covers vertical slicing,
  tracer bullets, interface design for testability, and mocking at system boundaries.
---

# Test-Driven Development

## Philosophy

**Core principle:** Tests verify behavior through public interfaces, not implementation
details. Code can change entirely; tests shouldn't.

**The Iron Law:** No production code without a failing test first. Write code before
the test? Delete it. Start over. No exceptions — not as "reference," not to "adapt."

If you didn't watch the test fail, you don't know if it tests the right thing.

## When to Use

**Always:** New features, bug fixes, refactoring, behavior changes.

**Exceptions (ask your human partner):** Throwaway prototypes, generated code, config files.

## Anti-Pattern: Horizontal Slices

**DO NOT write all tests first, then all implementation.**

```
WRONG (horizontal):
  RED:   test1, test2, test3, test4, test5
  GREEN: impl1, impl2, impl3, impl4, impl5

RIGHT (vertical):
  RED→GREEN: test1→impl1
  RED→GREEN: test2→impl2
  RED→GREEN: test3→impl3
```

Tests written in bulk test _imagined_ behavior, not _actual_ behavior. You outrun your
headlights, committing to test structure before understanding the implementation. Each
test should respond to what you learned from the previous cycle.

## Workflow

### 1. Planning

Before writing any code:

- [ ] Confirm with user what interface changes are needed
- [ ] Confirm which behaviors to test (prioritize — you can't test everything)
- [ ] Identify opportunities for [deep modules](./references/interface-design.md) (small interface, deep impl)
- [ ] Design interfaces for [testability](./references/interface-design.md) (DI, returns > side effects)
- [ ] List the behaviors to test (not implementation steps)
- [ ] Get user approval on the plan

### 2. Tracer Bullet

Write ONE test that confirms ONE thing about the system end-to-end:

```
RED:   Write test for first behavior → test fails
GREEN: Write minimal code to pass → test passes
```

This proves the path works. Everything else builds on it.

### 3. Red-Green-Refactor Loop

For each remaining behavior:

#### RED — Write Failing Test

One minimal test showing what should happen.

```typescript
// GOOD: Clear name, tests real behavior, one thing
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };
  const result = await retryOperation(operation);
  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```

Requirements: one behavior, clear name, real code (no mocks unless unavoidable).

#### Verify RED — Watch It Fail

**MANDATORY. Never skip.**

Confirm: test fails (not errors), failure message is expected, fails because feature
is missing (not typos). Test passes immediately? You're testing existing behavior — fix test.

#### GREEN — Minimal Code

Write the simplest code to pass the test. Don't add features, refactor other code,
or "improve" beyond the test.

```typescript
// GOOD: Just enough to pass
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try { return await fn(); }
    catch (e) { if (i === 2) throw e; }
  }
  throw new Error('unreachable');
}
```

#### Verify GREEN — Watch It Pass

**MANDATORY.** Confirm: test passes, other tests still pass, output pristine.

#### REFACTOR — Clean Up

After green only. Remove duplication, improve names, extract helpers, deepen modules.
Keep tests green. Don't add behavior. See [refactoring.md](./references/refactoring.md).

**Never refactor while RED.** Get to GREEN first.

### 4. Repeat

Next failing test for next behavior.

## Checklist Per Cycle

```
[ ] Test describes behavior, not implementation
[ ] Test uses public interface only
[ ] Test would survive internal refactor
[ ] Watched test fail before implementing
[ ] Code is minimal for this test
[ ] No speculative features added
[ ] All tests pass after change
```

## When Stuck

| Problem | Solution |
|---------|----------|
| Don't know how to test | Write wished-for API. Write assertion first. Ask your human partner. |
| Test too complicated | Design too complicated. Simplify interface. |
| Must mock everything | Code too coupled. Use dependency injection. |
| Test setup huge | Extract helpers. Still complex? Simplify design. |

## Debugging Integration

Bug found? Write failing test reproducing it. Follow TDD cycle. Test proves fix and
prevents regression. Never fix bugs without a test.

## References

- [discipline.md](./references/discipline.md) — Why TDD order matters, common rationalizations debunked, red flags
- [test-quality.md](./references/test-quality.md) — Good vs bad tests, when to mock, mocking at system boundaries
- [interface-design.md](./references/interface-design.md) — Deep modules, dependency injection, testable interfaces
- [refactoring.md](./references/refactoring.md) — Refactor candidates after GREEN
