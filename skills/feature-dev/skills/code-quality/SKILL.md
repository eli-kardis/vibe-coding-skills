---
name: code-quality
description: Code review guidelines and quality standards for ensuring clean, maintainable, and bug-free code. This skill should be used when reviewing code, checking for issues, or ensuring code meets quality standards. Use during Phase 6 of feature development.
---

# Code Quality

Guidelines for reviewing code and ensuring it meets quality standards.

## Review Philosophy

1. **Be thorough but practical**: Focus on issues that matter
2. **Prioritize by impact**: Critical bugs > Maintainability > Style
3. **Provide solutions**: Don't just point out problems
4. **Consider context**: Hotfix vs. new feature have different standards

## Review Process

### Step 1: Quick Scan

**Goal**: Get overall impression (2-3 minutes)

- [ ] Scope appropriate for task?
- [ ] Clear commit messages?
- [ ] Tests included?
- [ ] Documentation updated?

### Step 2: Deep Review

**Goal**: Thorough analysis of code quality

#### Correctness
- Logic errors
- Edge cases not handled
- Race conditions
- Null/undefined handling
- Type safety issues

#### Security
- Input validation
- SQL injection risks
- XSS vulnerabilities
- Hardcoded secrets
- Permission checks

#### Performance
- Unnecessary database queries
- N+1 query problems
- Memory leaks
- Expensive operations in loops
- Missing caching opportunities

#### Maintainability
- Code duplication
- Function too long (>30 lines)
- Complex conditionals
- Poor naming
- Missing documentation

### Step 3: Categorize Issues

**Critical** (Must fix):
- Bugs that will break functionality
- Security vulnerabilities
- Data integrity issues

**Important** (Should fix):
- Code that's hard to maintain
- Missing error handling
- Performance issues

**Minor** (Nice to fix):
- Style inconsistencies
- Minor naming improvements
- Documentation gaps

---

## Quality Checklist

### Functionality
- [ ] Does the code do what it's supposed to?
- [ ] Are edge cases handled?
- [ ] Are error states handled gracefully?
- [ ] Is behavior consistent with similar features?

### Code Structure
- [ ] Functions are small and focused?
- [ ] No deep nesting (>3 levels)?
- [ ] Logic is easy to follow?
- [ ] No duplicate code?

### Error Handling
- [ ] All async operations have error handling?
- [ ] Errors are logged appropriately?
- [ ] User-facing errors are helpful?
- [ ] Errors don't leak sensitive info?

### Testing
- [ ] Unit tests for core logic?
- [ ] Edge cases tested?
- [ ] Tests are readable and maintainable?
- [ ] Mocks used appropriately?

### Documentation
- [ ] Complex logic explained?
- [ ] Public APIs documented?
- [ ] README updated if needed?

---

## Common Issues

### Anti-Patterns to Catch

```typescript
// 1. God Functions (do too much)
function handleEverything(input) {
  // 200 lines doing validation, API calls,
  // database updates, email sending...
}

// 2. Deep Nesting
if (user) {
  if (user.isActive) {
    if (user.hasPermission) {
      if (feature.isEnabled) {
        // Actual logic buried deep
      }
    }
  }
}

// 3. Magic Numbers/Strings
if (status === 3) { /* what is 3? */ }
setTimeout(fn, 86400000) // what's this number?

// 4. Swallowed Errors
try {
  await riskyOperation()
} catch (e) {
  // silently failing
}

// 5. Inconsistent Returns
function getUser(id) {
  if (!id) return // returns undefined
  const user = db.find(id)
  if (!user) return null // returns null
  return user // returns User
}
```

### Refactoring Suggestions

```typescript
// Deep Nesting → Early Returns
function processUser(user: User | null) {
  if (!user) return null
  if (!user.isActive) return null
  if (!user.hasPermission) return null
  if (!feature.isEnabled) return null

  // Clear logic here
  return doWork(user)
}

// Magic Numbers → Named Constants
const ORDER_STATUS_COMPLETED = 3
const ONE_DAY_MS = 24 * 60 * 60 * 1000

// Swallowed Errors → Proper Handling
try {
  await riskyOperation()
} catch (error) {
  logger.error('Operation failed', { error })
  throw new OperationError('Could not complete operation', { cause: error })
}
```

---

## Review Feedback Template

```markdown
## Review Summary

### Critical Issues (must fix)
1. **[file:line]** - [Issue description]
   - Problem: [What's wrong]
   - Impact: [What could happen]
   - Fix: [Suggested solution]

### Important Issues (should fix)
1. **[file:line]** - [Issue description]
   - [Explanation and suggestion]

### Minor Issues (nice to fix)
1. **[file:line]** - [Issue description]

### Positive Observations
- [What's done well]

### Overall Assessment
[APPROVED / NEEDS CHANGES / NEEDS MAJOR REVISION]
```

---

## Confidence Scoring

Rate each finding 0-100:

| Score | Meaning |
|-------|---------|
| 80-100 | Definitely a problem, must fix |
| 60-79 | Very likely a problem, should fix |
| 40-59 | Possibly a problem, review carefully |
| 20-39 | Might be an issue, but uncertain |
| 0-19 | Probably not an issue |

**Only report issues with confidence ≥ 60**

---

## References

For detailed checklists, see:
- `references/review-checklist.md`
- `references/common-issues.md`
