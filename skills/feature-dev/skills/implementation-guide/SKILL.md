---
name: implementation-guide
description: Best practices for implementing features with clean, maintainable code. This skill should be used during the implementation phase of feature development to ensure code quality and consistency. Use during Phase 5 of feature development.
---

# Implementation Guide

Best practices for implementing features that are clean, maintainable, and follow established patterns.

## Core Principles

1. **Follow conventions**: Match existing codebase style
2. **Write readable code**: Code is read more than written
3. **Handle errors properly**: Fail gracefully with useful messages
4. **Test as you build**: Don't save testing for the end
5. **Commit incrementally**: Small, focused commits

## Implementation Process

### Step 1: Preparation

Before writing code:

1. **Read the architecture blueprint**
   - Understand the chosen approach
   - Know all files to create/modify
   - Understand integration points

2. **Set up the environment**
   - Ensure dependencies are installed
   - Verify dev server is running
   - Check tests are passing

3. **Create feature branch**
   ```bash
   git checkout -b feature/feature-name
   ```

### Step 2: Implementation Order

**Build in layers** (dependency order):

1. **Types/Interfaces first**
   - Define data structures
   - Create type definitions
   - Document expected shapes

2. **Core logic second**
   - Implement business logic
   - Create utility functions
   - Build services

3. **Integration third**
   - Connect to existing code
   - Wire up dependencies
   - Configure routes/handlers

4. **UI last** (if applicable)
   - Build components
   - Connect to state
   - Style and polish

### Step 3: Writing Clean Code

#### Naming Conventions

```typescript
// Variables: camelCase, descriptive
const userEmail = 'test@example.com'
const isLoading = false
const errorMessage = 'Something went wrong'

// Functions: camelCase, verb + noun
function validateUser(user: User): boolean
function calculateTotal(items: Item[]): number
async function fetchUserData(userId: string): Promise<User>

// Classes: PascalCase
class UserService {}
class OrderRepository {}

// Constants: SCREAMING_SNAKE_CASE
const MAX_RETRIES = 3
const API_BASE_URL = '/api/v1'

// Types/Interfaces: PascalCase
interface UserProfile {}
type OrderStatus = 'pending' | 'completed'
```

#### Function Guidelines

```typescript
// Keep functions small (< 20 lines ideally)
// Single responsibility
// Clear inputs and outputs

// Bad
function processOrder(order, user, settings, options) {
  // 100 lines of mixed concerns
}

// Good
function validateOrder(order: Order): ValidationResult
function applyDiscounts(order: Order, discounts: Discount[]): Order
function calculateTax(subtotal: number, region: Region): number
function createInvoice(order: Order, user: User): Invoice
```

#### Error Handling

```typescript
// Use specific error types
class ValidationError extends Error {
  constructor(
    message: string,
    public field: string,
    public code: string
  ) {
    super(message)
    this.name = 'ValidationError'
  }
}

// Handle errors at boundaries
async function createUser(input: CreateUserInput) {
  try {
    const validated = validateInput(input)
    const user = await userRepository.create(validated)
    return { success: true, user }
  } catch (error) {
    if (error instanceof ValidationError) {
      return { success: false, error: error.message, field: error.field }
    }
    logger.error('Unexpected error creating user', { error, input })
    throw error // Let caller handle unexpected errors
  }
}
```

### Step 4: Code Organization

#### File Structure

```
feature/
├── index.ts           # Public exports only
├── types.ts           # Type definitions
├── constants.ts       # Constants and config
├── utils.ts           # Helper functions
├── service.ts         # Business logic
├── repository.ts      # Data access
└── __tests__/         # Tests
    ├── service.test.ts
    └── utils.test.ts
```

#### Import Organization

```typescript
// 1. External dependencies
import { useState, useEffect } from 'react'
import { z } from 'zod'

// 2. Internal shared modules
import { Button } from '@/components/ui/button'
import { useToast } from '@/hooks/use-toast'

// 3. Relative imports (closest to furthest)
import { FeatureService } from './service'
import { validateInput } from './utils'
import type { FeatureInput } from './types'
```

### Step 5: Documentation

#### Inline Comments

```typescript
// Explain WHY, not WHAT
// Bad: Increment counter by 1
// Good: Track retries for exponential backoff

// Calculate exponential backoff delay
// Uses base delay of 1s with max of 30s
const delay = Math.min(1000 * Math.pow(2, retryCount), 30000)
```

#### JSDoc for Public APIs

```typescript
/**
 * Creates a new user account.
 *
 * @param input - User creation input
 * @param input.email - Valid email address
 * @param input.name - User's display name
 * @returns The created user or validation errors
 *
 * @example
 * const result = await createUser({
 *   email: 'user@example.com',
 *   name: 'John Doe'
 * })
 */
export async function createUser(input: CreateUserInput): Promise<CreateUserResult>
```

---

## Checklist Before Commit

- [ ] Code follows project conventions
- [ ] Types are properly defined
- [ ] Errors are handled gracefully
- [ ] Functions are small and focused
- [ ] No console.log left behind
- [ ] No hardcoded secrets or credentials
- [ ] Imports are organized
- [ ] Comments explain "why" not "what"
- [ ] Tests cover main scenarios

---

## References

For detailed coding practices, see:
- `references/coding-best-practices.md`
