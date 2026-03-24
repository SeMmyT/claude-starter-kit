# Refactor Candidates

After the TDD cycle reaches GREEN, look for these improvement opportunities.
Run tests after each refactor step — stay green throughout.

## Common Candidates

- **Duplication** → Extract function/class
- **Long methods** → Break into private helpers (keep tests on public interface)
- **Shallow modules** → Combine or deepen (small interface, deep implementation)
- **Feature envy** → Move logic to where data lives
- **Primitive obsession** → Introduce value objects
- **Existing code** the new code reveals as problematic

## Rules

- **Never refactor while RED** — get to GREEN first
- **One refactor at a time** — run tests between each change
- **Don't add behavior** during refactoring — that's a new RED cycle
- **Tests should not change** during refactoring — if they do, you're changing behavior
- Consider what new code reveals about existing code — refactoring isn't limited to what you just wrote
