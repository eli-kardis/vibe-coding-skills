---
name: architecture-design
description: Systematic approach to designing feature architectures by analyzing existing patterns and creating implementation blueprints. This skill should be used when designing new features, evaluating trade-offs between approaches, or creating technical specifications. Use during Phase 4 of feature development.
---

# Architecture Design

A systematic approach to designing feature architectures that integrate seamlessly with existing code while maintaining quality and maintainability.

## Core Principles

1. **Follow existing patterns**: Match the codebase's established conventions
2. **Consider trade-offs**: Every decision has pros and cons
3. **Design for change**: Anticipate future modifications
4. **Keep it simple**: The simplest solution that meets requirements wins

## Design Process

### Step 1: Pattern Analysis

**Goal**: Understand existing architectural patterns

**Analyze**:
- Folder structure and organization
- Naming conventions
- Abstraction layers
- Common design patterns
- Error handling approaches
- State management patterns

**Document findings**:
```
Pattern: [Name]
Location: [Examples with file paths]
Purpose: [Why this pattern exists]
```

### Step 2: Approach Generation

**Goal**: Generate multiple valid approaches

**Approach types**:

1. **Minimal Changes**
   - Smallest modification footprint
   - Maximum reuse of existing code
   - Fastest to implement
   - Lowest risk

2. **Clean Architecture**
   - Best separation of concerns
   - Most testable
   - Most maintainable long-term
   - May require refactoring

3. **Pragmatic Balance**
   - Balance of speed and quality
   - Good-enough abstractions
   - Moderate refactoring
   - Reasonable future-proofing

### Step 3: Trade-off Analysis

**Goal**: Evaluate each approach objectively

**Evaluation criteria**:

| Criterion | Weight | Description |
|-----------|--------|-------------|
| Implementation Speed | Medium | Time to complete |
| Maintainability | High | Ease of future changes |
| Testability | High | Ability to test in isolation |
| Risk | High | Chance of breaking existing features |
| Consistency | Medium | Match with existing patterns |
| Scalability | Low-Medium | Handle growth |

### Step 4: Blueprint Creation

**Goal**: Create detailed implementation plan

**Blueprint includes**:

1. **Component Design**
   - New files to create
   - Existing files to modify
   - Interfaces and contracts

2. **Data Flow**
   - Entry points
   - Transformations
   - Outputs

3. **Integration Points**
   - Where new code connects to existing
   - Required interfaces
   - Potential conflicts

4. **Build Sequence**
   - Order of implementation
   - Dependencies between components
   - Testing checkpoints

---

## Architecture Templates

### Template: New Feature Module

```
feature-name/
├── components/           # UI components
│   ├── FeatureList.tsx
│   └── FeatureItem.tsx
├── hooks/               # Custom hooks
│   └── useFeature.ts
├── services/            # API/business logic
│   └── featureService.ts
├── types/               # TypeScript types
│   └── feature.types.ts
├── utils/               # Helper functions
│   └── featureUtils.ts
└── index.ts             # Public exports
```

### Template: API Endpoint

```
api/
├── routes/
│   └── feature.route.ts    # Route definitions
├── controllers/
│   └── feature.controller.ts # Request handlers
├── services/
│   └── feature.service.ts   # Business logic
├── validators/
│   └── feature.validator.ts # Input validation
└── types/
    └── feature.types.ts     # Type definitions
```

---

## Decision Matrix Template

| Factor | Approach A | Approach B | Approach C |
|--------|------------|------------|------------|
| Speed | Fast | Medium | Slow |
| Maintainability | Low | High | Medium |
| Risk | Low | Medium | Low |
| Testability | Medium | High | High |
| **Recommendation** | Quick fixes | New features | Refactoring |

---

## Common Patterns

### Repository Pattern
```typescript
interface Repository<T> {
  findById(id: string): Promise<T | null>
  findAll(): Promise<T[]>
  create(data: Partial<T>): Promise<T>
  update(id: string, data: Partial<T>): Promise<T>
  delete(id: string): Promise<void>
}
```

### Service Pattern
```typescript
class FeatureService {
  constructor(
    private repository: FeatureRepository,
    private validator: FeatureValidator
  ) {}

  async create(input: CreateInput): Promise<Feature> {
    const validated = this.validator.validate(input)
    return this.repository.create(validated)
  }
}
```

### Factory Pattern
```typescript
function createFeature(type: FeatureType): Feature {
  switch (type) {
    case 'A': return new FeatureA()
    case 'B': return new FeatureB()
    default: throw new Error(`Unknown type: ${type}`)
  }
}
```

---

## References

For detailed patterns, see:
- `references/design-patterns.md`
- `references/trade-off-analysis.md`
