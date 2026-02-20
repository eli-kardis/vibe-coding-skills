# Test Patterns Reference

## Setup and Teardown

### Global Setup
```typescript
// jest.setup.ts
beforeAll(async () => {
  await database.connect()
})

afterAll(async () => {
  await database.disconnect()
})
```

### Per-Test Cleanup
```typescript
describe('UserService', () => {
  beforeEach(async () => {
    await database.clear('users')
  })

  afterEach(() => {
    jest.clearAllMocks()
  })
})
```

---

## Test Data Patterns

### Factory Pattern
```typescript
function createUser(overrides: Partial<User> = {}): User {
  return {
    id: generateId(),
    email: 'test@example.com',
    name: 'Test User',
    createdAt: new Date(),
    ...overrides
  }
}

// Usage
const admin = createUser({ role: 'admin' })
const inactive = createUser({ isActive: false })
```

### Builder Pattern
```typescript
class UserBuilder {
  private user: Partial<User> = {}

  withEmail(email: string) {
    this.user.email = email
    return this
  }

  asAdmin() {
    this.user.role = 'admin'
    return this
  }

  build(): User {
    return {
      id: generateId(),
      email: 'test@example.com',
      name: 'Test User',
      role: 'user',
      ...this.user
    }
  }
}

// Usage
const admin = new UserBuilder().asAdmin().build()
```

---

## Assertion Patterns

### Object Matching
```typescript
expect(user).toMatchObject({
  email: 'test@example.com',
  name: 'Test User'
})

expect(user).toEqual(expect.objectContaining({
  email: expect.stringContaining('@')
}))
```

### Array Matching
```typescript
expect(users).toContainEqual(expect.objectContaining({ id: '123' }))
expect(users).toHaveLength(3)
expect(users.map(u => u.id)).toEqual(['1', '2', '3'])
```

### Async Assertions
```typescript
await expect(asyncFn()).resolves.toBe('result')
await expect(asyncFn()).rejects.toThrow('Error message')
```

### Custom Matchers
```typescript
expect.extend({
  toBeValidEmail(received) {
    const pass = /\S+@\S+\.\S+/.test(received)
    return {
      pass,
      message: () => `expected ${received} to be valid email`
    }
  }
})

expect('test@example.com').toBeValidEmail()
```

---

## React Testing Patterns

### Component Rendering
```tsx
import { render, screen } from '@testing-library/react'

test('renders user name', () => {
  render(<UserProfile user={{ name: 'John' }} />)
  expect(screen.getByText('John')).toBeInTheDocument()
})
```

### User Interactions
```tsx
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'

test('submits form', async () => {
  const onSubmit = jest.fn()
  render(<Form onSubmit={onSubmit} />)

  await userEvent.type(screen.getByLabelText('Email'), 'test@example.com')
  await userEvent.click(screen.getByRole('button', { name: 'Submit' }))

  expect(onSubmit).toHaveBeenCalledWith({ email: 'test@example.com' })
})
```

### Async Components
```tsx
test('loads user data', async () => {
  render(<UserProfile userId="123" />)

  expect(screen.getByText('Loading...')).toBeInTheDocument()

  await waitFor(() => {
    expect(screen.getByText('John Doe')).toBeInTheDocument()
  })
})
```

---

## API Testing Patterns

### Supertest
```typescript
import request from 'supertest'
import app from './app'

describe('GET /api/users', () => {
  it('returns paginated users', async () => {
    const response = await request(app)
      .get('/api/users')
      .query({ page: 1, limit: 10 })
      .set('Authorization', `Bearer ${token}`)

    expect(response.status).toBe(200)
    expect(response.body.data).toHaveLength(10)
    expect(response.body.pagination.page).toBe(1)
  })
})
```

### Error Responses
```typescript
it('returns 400 for invalid input', async () => {
  const response = await request(app)
    .post('/api/users')
    .send({ email: 'invalid' })

  expect(response.status).toBe(400)
  expect(response.body.errors).toContainEqual(
    expect.objectContaining({ field: 'email' })
  )
})
```

---

## Database Testing Patterns

### Test Database
```typescript
beforeAll(async () => {
  await db.migrate.latest()
})

afterAll(async () => {
  await db.destroy()
})

beforeEach(async () => {
  await db('users').truncate()
})
```

### Transaction Rollback
```typescript
let trx: Transaction

beforeEach(async () => {
  trx = await db.transaction()
})

afterEach(async () => {
  await trx.rollback()
})
```

---

## Snapshot Testing

### When to Use
- UI components with stable output
- API response structures
- Config/JSON generation

### When to Avoid
- Dynamic content (dates, IDs)
- Large objects
- Frequently changing code

### Example
```typescript
test('renders correctly', () => {
  const tree = render(<Button label="Click me" />)
  expect(tree).toMatchSnapshot()
})
```

---

## Test Organization

### Describe Blocks
```typescript
describe('OrderService', () => {
  describe('create', () => {
    it('creates order with valid items')
    it('throws for empty cart')
  })

  describe('cancel', () => {
    it('refunds payment')
    it('restores inventory')
  })
})
```

### Test File Naming
```
src/
├── services/
│   └── order.ts
├── __tests__/
│   └── order.test.ts
# or
src/
├── services/
│   ├── order.ts
│   └── order.test.ts
```
