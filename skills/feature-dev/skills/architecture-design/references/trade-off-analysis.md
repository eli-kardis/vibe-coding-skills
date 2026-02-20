# Trade-off Analysis Guide

## Framework for Evaluating Approaches

### 1. Impact Assessment Matrix

| Dimension | Questions to Ask |
|-----------|-----------------|
| **Speed** | How long to implement? Dependencies? |
| **Risk** | What could break? How severe? |
| **Maintainability** | How easy to modify later? |
| **Testability** | Can units be tested in isolation? |
| **Scalability** | Will it handle growth? |
| **Complexity** | How hard to understand? |

### 2. Scoring Template

Rate each approach 1-5 for each dimension:

```
Approach A: Minimal Changes
├── Speed:          ★★★★★ (5) - Fastest to implement
├── Risk:           ★★★★☆ (4) - Low risk, minimal changes
├── Maintainability: ★★☆☆☆ (2) - May create tech debt
├── Testability:    ★★★☆☆ (3) - Moderate
├── Scalability:    ★★☆☆☆ (2) - Limited
└── Total:          16/25

Approach B: Clean Architecture
├── Speed:          ★★☆☆☆ (2) - Slower, more work
├── Risk:           ★★★☆☆ (3) - Moderate, more changes
├── Maintainability: ★★★★★ (5) - Excellent long-term
├── Testability:    ★★★★★ (5) - Highly testable
├── Scalability:    ★★★★★ (5) - Designed for growth
└── Total:          20/25

Approach C: Pragmatic Balance
├── Speed:          ★★★★☆ (4) - Reasonable time
├── Risk:           ★★★★☆ (4) - Controlled changes
├── Maintainability: ★★★★☆ (4) - Good balance
├── Testability:    ★★★★☆ (4) - Good coverage
├── Scalability:    ★★★☆☆ (3) - Adequate
└── Total:          19/25
```

---

## Common Trade-offs

### Speed vs. Quality

| Fast Approach | Quality Approach |
|---------------|-----------------|
| Copy-paste code | Create abstractions |
| Inline everything | Extract components |
| Skip edge cases | Handle all scenarios |
| Minimal testing | Comprehensive tests |

**Decision guide**:
- Prototype/POC → Speed
- Production feature → Quality
- Hotfix → Speed, then refactor

### Flexibility vs. Simplicity

| Flexible Approach | Simple Approach |
|-------------------|-----------------|
| Configuration options | Hardcoded values |
| Plugin architecture | Direct implementation |
| Abstract interfaces | Concrete classes |
| Multiple strategies | Single algorithm |

**Decision guide**:
- Known future requirements → Flexibility
- YAGNI applies → Simplicity
- Core business logic → Flexibility
- Utility code → Simplicity

### Performance vs. Maintainability

| Performant Approach | Maintainable Approach |
|--------------------|----------------------|
| Inline code | Extract functions |
| Caching everywhere | Simple queries |
| Complex algorithms | Readable code |
| Tight coupling | Loose coupling |

**Decision guide**:
- Proven bottleneck → Performance
- Premature optimization → Maintainability
- Critical path → Measure first

---

## Decision Trees

### New Feature

```
Is it a one-time fix?
├── Yes → Minimal Changes
└── No
    ├── Will it change frequently?
    │   ├── Yes → Clean Architecture
    │   └── No → Pragmatic Balance
    └── Is it core business logic?
        ├── Yes → Clean Architecture
        └── No → Pragmatic Balance
```

### Refactoring

```
What's the scope?
├── Single file → Just fix it
├── Module → Plan carefully
└── System-wide
    ├── Can do incrementally?
    │   ├── Yes → Strangler Fig pattern
    │   └── No → Big Bang (risky)
```

---

## Red Flags

### Over-Engineering Signs
- Generic solutions for specific problems
- Too many abstraction layers
- Premature performance optimization
- "Future-proofing" without clear requirements

### Under-Engineering Signs
- Copy-pasted code blocks
- God classes/functions
- No separation of concerns
- Ignored edge cases

---

## Recommendation Template

```markdown
## Recommendation: [Approach Name]

### Rationale
[Why this approach is best for this situation]

### Trade-offs Accepted
- [Trade-off 1]: Accepting [downside] for [benefit]
- [Trade-off 2]: [explanation]

### Mitigation Strategies
- [How to minimize downsides]

### Implementation Phases
1. [Phase 1 with deliverables]
2. [Phase 2 with deliverables]

### Success Criteria
- [How to know it's working]
```
