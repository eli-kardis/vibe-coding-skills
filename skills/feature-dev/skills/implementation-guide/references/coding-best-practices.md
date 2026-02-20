# Coding Best Practices

## DRY (Don't Repeat Yourself)

### Before (Repetitive)
```typescript
async function getUser(id: string) {
  try {
    const response = await fetch(`/api/users/${id}`)
    if (!response.ok) throw new Error('Failed to fetch')
    return await response.json()
  } catch (error) {
    console.error('Error fetching user:', error)
    throw error
  }
}

async function getOrder(id: string) {
  try {
    const response = await fetch(`/api/orders/${id}`)
    if (!response.ok) throw new Error('Failed to fetch')
    return await response.json()
  } catch (error) {
    console.error('Error fetching order:', error)
    throw error
  }
}
```

### After (DRY)
```typescript
async function fetchResource<T>(endpoint: string): Promise<T> {
  try {
    const response = await fetch(endpoint)
    if (!response.ok) throw new Error(`Failed to fetch ${endpoint}`)
    return await response.json()
  } catch (error) {
    console.error(`Error fetching ${endpoint}:`, error)
    throw error
  }
}

const getUser = (id: string) => fetchResource<User>(`/api/users/${id}`)
const getOrder = (id: string) => fetchResource<Order>(`/api/orders/${id}`)
```

---

## SOLID Principles

### S - Single Responsibility

```typescript
// Bad: One class doing too much
class UserManager {
  validateEmail(email: string) {}
  hashPassword(password: string) {}
  saveToDatabase(user: User) {}
  sendWelcomeEmail(user: User) {}
  generateAvatar(user: User) {}
}

// Good: Separated responsibilities
class UserValidator { validate(input: UserInput) {} }
class PasswordService { hash(password: string) {} }
class UserRepository { save(user: User) {} }
class EmailService { sendWelcome(user: User) {} }
class AvatarService { generate(user: User) {} }
```

### O - Open/Closed

```typescript
// Open for extension, closed for modification

interface PaymentProcessor {
  process(amount: number): Promise<Result>
}

class StripeProcessor implements PaymentProcessor {
  async process(amount: number) { /* Stripe logic */ }
}

class PayPalProcessor implements PaymentProcessor {
  async process(amount: number) { /* PayPal logic */ }
}

// Adding new payment method doesn't modify existing code
class CryptoProcessor implements PaymentProcessor {
  async process(amount: number) { /* Crypto logic */ }
}
```

### D - Dependency Inversion

```typescript
// Depend on abstractions, not concretions

// Bad: Tight coupling
class OrderService {
  private db = new PostgresDatabase()

  async createOrder(order: Order) {
    await this.db.insert('orders', order)
  }
}

// Good: Dependency injection
class OrderService {
  constructor(private repository: OrderRepository) {}

  async createOrder(order: Order) {
    await this.repository.save(order)
  }
}
```

---

## Async/Await Best Practices

### Sequential vs Parallel

```typescript
// Sequential (slow)
const user = await getUser(id)
const orders = await getOrders(userId)
const notifications = await getNotifications(userId)

// Parallel (fast)
const [user, orders, notifications] = await Promise.all([
  getUser(id),
  getOrders(userId),
  getNotifications(userId),
])
```

### Error Handling

```typescript
// Handle specific errors
try {
  const result = await riskyOperation()
} catch (error) {
  if (error instanceof NetworkError) {
    // Retry logic
  } else if (error instanceof ValidationError) {
    // Show user error
  } else {
    // Log and rethrow
    logger.error('Unexpected error', { error })
    throw error
  }
}
```

---

## React Best Practices

### Component Structure

```tsx
// 1. Imports
import { useState, useEffect } from 'react'

// 2. Types
interface Props {
  userId: string
  onUpdate: (user: User) => void
}

// 3. Component
export function UserProfile({ userId, onUpdate }: Props) {
  // 3a. Hooks at the top
  const [user, setUser] = useState<User | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  // 3b. Effects
  useEffect(() => {
    loadUser(userId).then(setUser).finally(() => setIsLoading(false))
  }, [userId])

  // 3c. Event handlers
  const handleSubmit = async (data: UpdateData) => {
    const updated = await updateUser(userId, data)
    onUpdate(updated)
  }

  // 3d. Early returns for loading/error states
  if (isLoading) return <Skeleton />
  if (!user) return <NotFound />

  // 3e. Main render
  return (
    <div>
      <UserHeader user={user} />
      <UserForm user={user} onSubmit={handleSubmit} />
    </div>
  )
}
```

### Custom Hooks

```tsx
// Extract reusable logic into hooks
function useUser(userId: string) {
  const [user, setUser] = useState<User | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState<Error | null>(null)

  useEffect(() => {
    setIsLoading(true)
    setError(null)

    fetchUser(userId)
      .then(setUser)
      .catch(setError)
      .finally(() => setIsLoading(false))
  }, [userId])

  return { user, isLoading, error }
}

// Usage
function UserProfile({ userId }) {
  const { user, isLoading, error } = useUser(userId)
  // ...
}
```

---

## Security Checklist

- [ ] Validate all user input
- [ ] Sanitize data before rendering (XSS)
- [ ] Use parameterized queries (SQL injection)
- [ ] Don't expose sensitive data in responses
- [ ] Use HTTPS for all external calls
- [ ] Rate limit public endpoints
- [ ] Log security events
- [ ] Don't log sensitive data (passwords, tokens)
