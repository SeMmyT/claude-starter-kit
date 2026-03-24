# Interface Design for Testability

## Deep Modules

From "A Philosophy of Software Design":

**Deep module** = small interface + lots of implementation

```
┌─────────────────────┐
│   Small Interface   │  ← Few methods, simple params
├─────────────────────┤
│                     │
│  Deep Implementation│  ← Complex logic hidden
│                     │
└─────────────────────┘
```

**Shallow module** = large interface + little implementation (avoid)

```
┌─────────────────────────────────┐
│       Large Interface           │  ← Many methods, complex params
├─────────────────────────────────┤
│  Thin Implementation            │  ← Just passes through
└─────────────────────────────────┘
```

When designing interfaces, ask:
- Can I reduce the number of methods?
- Can I simplify the parameters?
- Can I hide more complexity inside?

## Principles

### 1. Accept Dependencies, Don't Create Them

```typescript
// Testable
function processOrder(order, paymentGateway) {}

// Hard to test
function processOrder(order) {
  const gateway = new StripeGateway();
}
```

### 2. Return Results, Don't Produce Side Effects

```typescript
// Testable
function calculateDiscount(cart): Discount {}

// Hard to test
function applyDiscount(cart): void {
  cart.total -= discount;
}
```

### 3. Small Surface Area

- Fewer methods = fewer tests needed
- Fewer params = simpler test setup
- Hide complexity behind simple interfaces
- Combine shallow modules into deeper ones

## Design Feedback From Tests

Tests tell you about your design:

| Test Signal | Design Problem | Fix |
|-------------|---------------|-----|
| Test setup is huge | Too many dependencies | Extract facade, reduce params |
| Must mock everything | Tight coupling | Dependency injection |
| Can't test in isolation | Hidden dependencies | Make dependencies explicit |
| Test names are awkward | Unclear responsibilities | Rethink module boundaries |
| Lots of similar tests | Missing abstraction | Extract common behavior |
