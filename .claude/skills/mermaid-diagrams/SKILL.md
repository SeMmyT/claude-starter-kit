---
name: mermaid-diagrams
description: Generate beautiful mermaid diagrams (flowcharts, sequence, state, class, ER). Use when creating diagrams, visualizing architecture, data flows, or system design.
---

# Mermaid Diagrams

Create clear, beautiful diagrams with mermaid syntax. Render with `beautiful-mermaid` for themed SVG or ASCII output.

---

## Flowcharts

```mermaid
graph TD
  A[Start] --> B{Decision}
  B -->|Yes| C[Process]
  B -->|No| D[End]
  C --> D
```

**Directions:** `TD` (top-down), `LR` (left-right), `BT` (bottom-top), `RL` (right-left)

**Node Shapes:**
| Syntax | Shape |
|--------|-------|
| `[text]` | Rectangle |
| `(text)` | Rounded |
| `{text}` | Diamond |
| `([text])` | Stadium |
| `((text))` | Circle |
| `[[text]]` | Subroutine |
| `[(text)]` | Cylinder |
| `{{text}}` | Hexagon |

**Edges:**
| Syntax | Style |
|--------|-------|
| `-->` | Solid arrow |
| `-.->` | Dotted arrow |
| `==>` | Thick arrow |
| `---` | Line (no arrow) |
| `-->\|label\|` | With label |

**Subgraphs:**
```mermaid
graph TD
  subgraph Frontend
    A[React] --> B[Redux]
  end
  subgraph Backend
    C[API] --> D[DB]
  end
  B --> C
```

---

## Sequence Diagrams

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  participant D as Database

  C->>S: HTTP Request
  activate S
  S->>D: Query
  D-->>S: Results
  S-->>C: Response
  deactivate S
```

**Messages:**
| Syntax | Type |
|--------|------|
| `->>` | Solid line, arrow |
| `-->>` | Dotted line, arrow |
| `->>+` | Activate target |
| `->>-` | Deactivate target |

**Blocks:**
```mermaid
sequenceDiagram
  alt success
    A->>B: OK
  else failure
    A->>B: Error
  end

  loop Every minute
    A->>B: Heartbeat
  end

  opt optional
    A->>B: Maybe
  end
```

---

## State Diagrams

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Processing : start
  Processing --> Complete : done
  Processing --> Error : fail
  Complete --> [*]
  Error --> Idle : reset
```

**Composite States:**
```mermaid
stateDiagram-v2
  state Processing {
    [*] --> Parse
    Parse --> Validate
    Validate --> Execute
    Execute --> [*]
  }
```

---

## Class Diagrams

```mermaid
classDiagram
  class Animal {
    +String name
    -int age
    #String species
    +eat() void
    +sleep() void
  }

  Animal <|-- Dog
  Animal <|-- Cat

  Dog : +bark() void
  Cat : +meow() void
```

**Visibility:**
| Symbol | Meaning |
|--------|---------|
| `+` | Public |
| `-` | Private |
| `#` | Protected |
| `~` | Package |

**Relationships:**
| Syntax | Type |
|--------|------|
| `<\|--` | Inheritance |
| `*--` | Composition |
| `o--` | Aggregation |
| `-->` | Association |
| `..>` | Dependency |
| `..\|>` | Realization |

---

## ER Diagrams

```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ LINE_ITEM : contains
  PRODUCT ||--o{ LINE_ITEM : "is in"

  CUSTOMER {
    int id PK
    string name
    string email UK
  }

  ORDER {
    int id PK
    int customer_id FK
    date created_at
  }
```

**Cardinality:**
| Symbol | Meaning |
|--------|---------|
| `\|\|` | Exactly one |
| `o\|` | Zero or one |
| `}o` | Zero or many |
| `}\|` | One or many |

**Key Types:** `PK` (primary), `FK` (foreign), `UK` (unique)

---

## Rendering

### With beautiful-mermaid

```typescript
import { renderMermaid, renderMermaidAscii, THEMES } from 'beautiful-mermaid'

// SVG with theme
const svg = await renderMermaid(diagram, THEMES['tokyo-night'])

// Custom colors
const svg = await renderMermaid(diagram, {
  bg: '#1a1b26',
  fg: '#a9b1d6',
  accent: '#7aa2f7'
})

// ASCII for terminal
const ascii = renderMermaidAscii(diagram)
```

### Best Themes

| Theme | Type | Use for |
|-------|------|---------|
| `tokyo-night` | Dark | Code docs, terminals |
| `catppuccin-mocha` | Dark | Soft contrast |
| `github-dark` | Dark | GitHub READMEs |
| `github-light` | Light | Documentation |
| `zinc-light` | Light | Clean, minimal |

---

## Quick Reference

```
FLOWCHART:     graph TD; A[Box] --> B{Diamond} --> C((Circle))
SEQUENCE:      sequenceDiagram; A->>B: msg; B-->>A: reply
STATE:         stateDiagram-v2; [*] --> A; A --> B : event
CLASS:         classDiagram; class Foo { +method() }; Foo <|-- Bar
ER:            erDiagram; A ||--o{ B : has
```
