---
name: codebase-exploration
description: Systematic approach to understanding existing codebases before making changes. This skill should be used when exploring unfamiliar code, tracing feature implementations, or mapping architectural patterns. Use during Phase 2 of feature development.
---

# Codebase Exploration

A systematic approach to understanding existing code before making changes. Effective exploration prevents breaking existing functionality and ensures new code integrates seamlessly.

## Core Principles

1. **Read before writing**: Understand existing patterns before proposing changes
2. **Trace complete flows**: Follow code from entry to exit, not just isolated functions
3. **Document findings**: Create mental maps that inform architecture decisions
4. **Identify patterns**: Recognize recurring abstractions and conventions

## Exploration Process

### Step 1: Feature Discovery

**Goal**: Find entry points and core implementation files

**Actions**:
1. Search for feature-related keywords in filenames
2. Identify API endpoints, UI components, or CLI commands
3. Locate configuration files affecting the feature
4. Map feature boundaries

**Tools to use**:
- `Glob` for finding files by name pattern
- `Grep` for searching code content
- `Read` for examining file contents

### Step 2: Entry Point Analysis

**Goal**: Understand how users/systems interact with the feature

**Questions to answer**:
- Where does execution begin?
- What triggers the feature?
- What inputs are expected?
- What outputs are produced?

**Common entry points**:
- API routes: `routes/`, `api/`, `endpoints/`
- UI components: `components/`, `pages/`, `views/`
- CLI commands: `commands/`, `cli/`
- Event handlers: `handlers/`, `listeners/`

### Step 3: Code Flow Tracing

**Goal**: Follow execution from entry to completion

**Trace methodology**:
1. Start at entry point
2. Document each function call with file:line reference
3. Note data transformations at each step
4. Identify branching logic and edge cases
5. Track state changes and side effects

**Documentation format**:
```
Entry: api/users.ts:45 → handleUserCreate()
  ↓ Validates input via validators/user.ts:12
  ↓ Calls services/userService.ts:89 → createUser()
    ↓ Checks permissions: middleware/auth.ts:34
    ↓ Writes to DB: repositories/userRepo.ts:56
    ↓ Sends notification: services/emailService.ts:23
  ↓ Returns response: api/users.ts:67
```

### Step 4: Architecture Analysis

**Goal**: Understand the overall structure and patterns

**Layers to identify**:
1. **Presentation**: UI components, API routes
2. **Business Logic**: Services, use cases, domain models
3. **Data Access**: Repositories, database queries
4. **Infrastructure**: External services, utilities

**Patterns to recognize**:
- MVC, MVVM, Clean Architecture
- Repository pattern, Factory pattern
- Event-driven, Command pattern
- Dependency injection

### Step 5: Dependency Mapping

**Goal**: Understand what the feature depends on and what depends on it

**Internal dependencies**:
- Shared utilities and helpers
- Common components
- Shared state/stores
- Configuration

**External dependencies**:
- Third-party libraries
- External APIs
- Database connections
- File system access

### Step 6: Pattern Documentation

**Goal**: Document reusable patterns for new development

**Document**:
- Naming conventions (files, functions, variables)
- Error handling patterns
- Logging patterns
- Testing patterns
- Authentication/authorization patterns

---

## Output Template

When completing codebase exploration, produce a summary with:

### Feature Overview
Brief description of what the feature does.

### Entry Points
List with file:line references.

### Execution Flow
Step-by-step trace of main flow.

### Key Components
| Component | Location | Responsibility |
|-----------|----------|----------------|

### Architecture Insights
Patterns, layers, design decisions observed.

### Dependencies
Internal and external dependencies.

### Essential Files to Read
Ordered list of 5-10 files critical for understanding.

### Observations
Strengths, potential issues, improvement opportunities.

---

## Common Pitfalls

1. **Surface-level exploration**: Reading only top-level files misses integration details
2. **Ignoring tests**: Tests often reveal expected behavior and edge cases
3. **Missing configuration**: Config files explain environment-specific behavior
4. **Forgetting error paths**: Error handling reveals important edge cases
5. **Not checking history**: Git history shows why code evolved this way

---

## References

For detailed exploration patterns, see:
- `references/exploration-patterns.md`
- `references/file-tracing-guide.md`
