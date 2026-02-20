# Common Code Issues

## Security Issues

### SQL Injection
```typescript
// Bad
const query = `SELECT * FROM users WHERE id = '${userId}'`

// Good
const query = 'SELECT * FROM users WHERE id = $1'
const result = await db.query(query, [userId])
```

### XSS (Cross-Site Scripting)
```typescript
// Bad
element.innerHTML = userInput

// Good
element.textContent = userInput
// or use a sanitization library
```

### Exposed Secrets
```typescript
// Bad
const API_KEY = 'sk_live_abc123...'

// Good
const API_KEY = process.env.API_KEY
```

---

## Logic Errors

### Off-by-One
```typescript
// Bad - misses last element
for (let i = 0; i < array.length - 1; i++)

// Good
for (let i = 0; i < array.length; i++)
```

### Null/Undefined
```typescript
// Bad - crashes if user is null
const name = user.name

// Good
const name = user?.name ?? 'Anonymous'
```

### Type Coercion
```typescript
// Bad - '0' is truthy
if (count) { /* wrong for count = 0 */ }

// Good
if (count !== undefined && count !== null)
```

---

## Performance Issues

### N+1 Queries
```typescript
// Bad - N+1 queries
const orders = await getOrders()
for (const order of orders) {
  order.user = await getUser(order.userId) // Query in loop!
}

// Good - Single query with join
const orders = await getOrdersWithUsers()
```

### Expensive Operations in Loop
```typescript
// Bad
for (const item of items) {
  const result = expensiveComputation() // Same result each time!
  process(item, result)
}

// Good
const result = expensiveComputation()
for (const item of items) {
  process(item, result)
}
```

### Memory Leaks
```typescript
// Bad - no cleanup
useEffect(() => {
  const interval = setInterval(fetch, 1000)
  // Missing cleanup!
}, [])

// Good
useEffect(() => {
  const interval = setInterval(fetch, 1000)
  return () => clearInterval(interval)
}, [])
```

---

## React Issues

### Missing Dependencies
```typescript
// Bad
useEffect(() => {
  fetchUser(userId)
}, []) // Missing userId!

// Good
useEffect(() => {
  fetchUser(userId)
}, [userId])
```

### Unstable Keys
```typescript
// Bad - index as key for dynamic lists
{items.map((item, i) => <Item key={i} />)}

// Good - stable unique id
{items.map(item => <Item key={item.id} />)}
```

### State Object Mutation
```typescript
// Bad - mutating state directly
user.name = 'New Name'
setUser(user)

// Good - new object
setUser({ ...user, name: 'New Name' })
```

---

## Async Issues

### Unhandled Promise
```typescript
// Bad
async function process() {
  await riskyOperation() // No error handling
}

// Good
async function process() {
  try {
    await riskyOperation()
  } catch (error) {
    handleError(error)
  }
}
```

### Race Condition
```typescript
// Bad
let data
async function load() {
  data = await fetch() // Race if called twice
}

// Good
const loadOnce = once(async () => {
  return await fetch()
})
```

### Sequential When Could Be Parallel
```typescript
// Bad - sequential
const user = await getUser()
const orders = await getOrders()

// Good - parallel
const [user, orders] = await Promise.all([
  getUser(),
  getOrders()
])
```

---

## Code Smell Indicators

| Smell | Sign | Fix |
|-------|------|-----|
| God Class | Class > 500 lines | Split responsibilities |
| Long Method | Function > 30 lines | Extract functions |
| Deep Nesting | > 3 levels | Early returns |
| Magic Numbers | `if (x === 42)` | Named constants |
| Duplicate Code | Similar blocks | Extract function |
| Dead Code | Unreachable code | Delete it |
| Feature Envy | Accessing other object's data | Move method |
