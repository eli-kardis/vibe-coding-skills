---
name: testing-strategy
description: Comprehensive testing strategy for ensuring code correctness and reliability. This skill should be used when writing tests, validating implementations, or ensuring test coverage. Use during Phase 7 of feature development.
---

# Testing Strategy

A systematic approach to testing that ensures code correctness and catches issues before production.

## Testing Philosophy

1. **Test behavior, not implementation**: Tests should verify what code does, not how
2. **Write tests early**: Catch issues when they're cheap to fix
3. **Balance coverage with value**: 100% coverage isn't always the goal
4. **Make tests readable**: Tests are documentation

## Testing Pyramid

```
        /\
       /  \     E2E Tests (few)
      /----\    - User journeys
     /      \   - Critical paths
    /--------\  Integration Tests (some)
   /          \ - Component interaction
  /------------\Unit Tests (many)
 /              \- Individual functions
/________________\- Business logic
```

## Types of Tests

### Unit Tests

**Purpose**: Test individual functions/components in isolation

**Characteristics**:
- Fast (milliseconds)
- No external dependencies
- Focused on single behavior
- Use mocks for dependencies

**When to write**:
- Core business logic
- Utility functions
- Complex calculations
- State transformations

**Example**:
```typescript
describe('calculateTotal', () => {
  it('sums item prices', () => {
    const items = [{ price: 10 }, { price: 20 }]
    expect(calculateTotal(items)).toBe(30)
  })

  it('applies percentage discount', () => {
    const items = [{ price: 100 }]
    const discount = { type: 'percentage', value: 10 }
    expect(calculateTotal(items, discount)).toBe(90)
  })

  it('returns 0 for empty cart', () => {
    expect(calculateTotal([])).toBe(0)
  })
})
```

### Integration Tests

**Purpose**: Test multiple components working together

**Characteristics**:
- Slower (seconds)
- May use real database/services
- Test component boundaries
- Verify data flow

**When to write**:
- API endpoints
- Database operations
- External service integration
- Multi-step workflows

**Example**:
```typescript
describe('POST /api/orders', () => {
  it('creates order and updates inventory', async () => {
    const product = await createTestProduct({ stock: 10 })

    const response = await request(app)
      .post('/api/orders')
      .send({ productId: product.id, quantity: 2 })

    expect(response.status).toBe(201)
    expect(response.body.order.total).toBe(product.price * 2)

    const updatedProduct = await getProduct(product.id)
    expect(updatedProduct.stock).toBe(8)
  })
})
```

### E2E Tests

**Purpose**: Test complete user flows

**Characteristics**:
- Slowest (minutes)
- Real browser/environment
- Test critical paths only
- Most realistic

**When to write**:
- Critical user journeys (checkout, signup)
- Complex multi-page flows
- Smoke tests for deployments

**Example**:
```typescript
test('user can complete checkout', async ({ page }) => {
  await page.goto('/products')
  await page.click('[data-testid="product-1"]')
  await page.click('[data-testid="add-to-cart"]')
  await page.click('[data-testid="checkout"]')
  await page.fill('[name="email"]', 'test@example.com')
  await page.click('[data-testid="submit-order"]')

  await expect(page.locator('.order-confirmation')).toBeVisible()
})
```

---

## Test Structure

### AAA Pattern

```typescript
test('user creation', async () => {
  // Arrange - Set up test data
  const input = { email: 'test@example.com', name: 'Test User' }

  // Act - Execute the code under test
  const result = await createUser(input)

  // Assert - Verify the outcome
  expect(result.success).toBe(true)
  expect(result.user.email).toBe(input.email)
})
```

### Given-When-Then Pattern

```typescript
describe('order discount', () => {
  it('applies 10% discount for orders over $100', () => {
    // Given
    const order = createOrder({ subtotal: 150 })
    const rule = { threshold: 100, discount: 0.10 }

    // When
    const total = applyDiscount(order, rule)

    // Then
    expect(total).toBe(135) // 150 - 15
  })
})
```

---

## What to Test

### Always Test
- Core business logic
- Edge cases (empty, null, boundary values)
- Error handling paths
- Data transformations
- Authorization/permission checks

### Sometimes Test
- UI component rendering
- API contract compliance
- Performance benchmarks
- Browser compatibility

### Rarely Test
- Third-party library internals
- Framework functionality
- Auto-generated code
- Simple getters/setters

---

## Test Naming

### Pattern: `should [expected behavior] when [condition]`

```typescript
describe('validateEmail', () => {
  it('should return true when email has valid format')
  it('should return false when email is missing @')
  it('should return false when domain is missing')
  it('should throw when input is not a string')
})
```

### Pattern: `[action] [result]`

```typescript
describe('UserService', () => {
  describe('create', () => {
    it('creates user with valid input')
    it('throws ValidationError with invalid email')
    it('sends welcome email after creation')
  })
})
```

---

## Mocking Guidelines

### When to Mock
- External APIs
- Database (for unit tests)
- Time-dependent code
- Random values
- Environment-specific features

### When NOT to Mock
- Simple pure functions
- Data structures
- The code under test itself

### Mock Examples

```typescript
// Mock function
const sendEmail = jest.fn()

// Mock module
jest.mock('./emailService', () => ({
  sendEmail: jest.fn()
}))

// Mock time
jest.useFakeTimers()
jest.setSystemTime(new Date('2024-01-01'))

// Mock fetch
global.fetch = jest.fn(() =>
  Promise.resolve({
    ok: true,
    json: () => Promise.resolve({ data: 'test' })
  })
)
```

---

## Test Coverage

### Good Coverage Targets
- Statements: 80%+
- Branches: 70%+
- Functions: 90%+

### Quality Over Quantity

```typescript
// Bad - tests implementation, not behavior
it('calls fetch with correct URL', () => {
  fetchUser('123')
  expect(fetch).toHaveBeenCalledWith('/api/users/123')
})

// Good - tests actual behavior
it('returns user data', async () => {
  const user = await fetchUser('123')
  expect(user.id).toBe('123')
  expect(user.name).toBeDefined()
})
```

---

## References

For detailed patterns, see:
- `references/test-patterns.md`
