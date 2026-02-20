# Exploration Patterns

## Pattern 1: Top-Down Exploration

Start from user-facing entry points and drill down.

```
User Action → Route Handler → Service → Repository → Database
```

**When to use**: Understanding user flows, debugging issues

**Steps**:
1. Find the UI component or API route
2. Trace the handler function
3. Follow service calls
4. Track data access patterns

## Pattern 2: Bottom-Up Exploration

Start from data models and work up.

```
Database Schema → Repository → Service → API/UI
```

**When to use**: Understanding data structures, adding new fields

**Steps**:
1. Examine database migrations/schemas
2. Find repository/ORM models
3. Trace where models are used
4. Identify all consumers

## Pattern 3: Dependency Graph Exploration

Map all dependencies of a module.

**When to use**: Refactoring, understanding coupling

**Tools**:
- Import statements analysis
- Module dependency graphs
- Type definitions

## Pattern 4: Test-Driven Exploration

Use tests to understand expected behavior.

**When to use**: Complex logic, unclear documentation

**Steps**:
1. Find test files for the feature
2. Read test descriptions
3. Understand expected inputs/outputs
4. Note edge cases tested

## Pattern 5: Historical Exploration

Use git history to understand evolution.

**When to use**: Understanding "why" decisions, finding bug sources

**Commands**:
```bash
git log --oneline -- path/to/file
git blame path/to/file
git log -p --follow -- path/to/file
```

---

## Search Strategies

### Finding Entry Points

```
# API routes
Grep: "router\.(get|post|put|delete)"
Glob: "**/routes/**/*.ts"

# React components
Grep: "export (default )?function \w+"
Glob: "**/components/**/*.tsx"

# Event handlers
Grep: "on[A-Z]\w+="
Grep: "addEventListener"
```

### Finding Data Models

```
# TypeScript interfaces
Grep: "interface \w+"
Grep: "type \w+ ="

# Database models
Glob: "**/models/**/*.ts"
Glob: "**/entities/**/*.ts"
```

### Finding Services

```
Glob: "**/services/**/*.ts"
Grep: "class \w+Service"
Grep: "@Injectable"
```

---

## Documentation Checklist

When exploring, document:

- [ ] Entry points with file:line
- [ ] Main execution flow
- [ ] Key data structures
- [ ] External dependencies
- [ ] Configuration requirements
- [ ] Error handling approach
- [ ] Authentication/authorization
- [ ] Logging patterns
- [ ] Test coverage
- [ ] Technical debt or TODOs
