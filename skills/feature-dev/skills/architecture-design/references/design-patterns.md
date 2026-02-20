# Design Patterns Reference

## Creational Patterns

### Factory Pattern
**When**: Creating objects without exposing creation logic
**Example**: Creating different types of notifications

```typescript
interface Notification {
  send(message: string): void
}

class NotificationFactory {
  create(type: 'email' | 'sms' | 'push'): Notification {
    switch (type) {
      case 'email': return new EmailNotification()
      case 'sms': return new SMSNotification()
      case 'push': return new PushNotification()
    }
  }
}
```

### Builder Pattern
**When**: Constructing complex objects step by step
**Example**: Building query objects

```typescript
class QueryBuilder {
  private query: Query = {}

  select(...fields: string[]) {
    this.query.fields = fields
    return this
  }

  where(condition: Condition) {
    this.query.conditions.push(condition)
    return this
  }

  build(): Query {
    return this.query
  }
}

// Usage
const query = new QueryBuilder()
  .select('id', 'name')
  .where({ status: 'active' })
  .build()
```

### Singleton Pattern
**When**: Ensuring only one instance exists
**Example**: Database connection pool

```typescript
class Database {
  private static instance: Database

  private constructor() {}

  static getInstance(): Database {
    if (!Database.instance) {
      Database.instance = new Database()
    }
    return Database.instance
  }
}
```

---

## Structural Patterns

### Adapter Pattern
**When**: Making incompatible interfaces work together
**Example**: Wrapping third-party APIs

```typescript
// Third-party interface
interface LegacyPayment {
  processLegacyPayment(amount: number, currency: string): boolean
}

// Our interface
interface PaymentProcessor {
  process(payment: Payment): Promise<Result>
}

// Adapter
class LegacyPaymentAdapter implements PaymentProcessor {
  constructor(private legacy: LegacyPayment) {}

  async process(payment: Payment): Promise<Result> {
    const success = this.legacy.processLegacyPayment(
      payment.amount,
      payment.currency
    )
    return { success, transactionId: generateId() }
  }
}
```

### Decorator Pattern
**When**: Adding behavior without modifying original class
**Example**: Adding logging to services

```typescript
class LoggingDecorator implements Service {
  constructor(
    private service: Service,
    private logger: Logger
  ) {}

  async execute(input: Input): Promise<Output> {
    this.logger.info('Starting execution', { input })
    const result = await this.service.execute(input)
    this.logger.info('Completed execution', { result })
    return result
  }
}
```

### Facade Pattern
**When**: Simplifying complex subsystems
**Example**: Unified API for multiple services

```typescript
class OrderFacade {
  constructor(
    private inventory: InventoryService,
    private payment: PaymentService,
    private shipping: ShippingService
  ) {}

  async placeOrder(order: Order): Promise<OrderResult> {
    await this.inventory.reserve(order.items)
    const payment = await this.payment.charge(order.total)
    const shipment = await this.shipping.schedule(order)
    return { orderId: generateId(), payment, shipment }
  }
}
```

---

## Behavioral Patterns

### Strategy Pattern
**When**: Selecting algorithms at runtime
**Example**: Different pricing strategies

```typescript
interface PricingStrategy {
  calculate(basePrice: number): number
}

class RegularPricing implements PricingStrategy {
  calculate(basePrice: number) { return basePrice }
}

class PremiumPricing implements PricingStrategy {
  calculate(basePrice: number) { return basePrice * 0.9 }
}

class PricingContext {
  constructor(private strategy: PricingStrategy) {}

  setStrategy(strategy: PricingStrategy) {
    this.strategy = strategy
  }

  getPrice(basePrice: number) {
    return this.strategy.calculate(basePrice)
  }
}
```

### Observer Pattern
**When**: Notifying multiple objects of state changes
**Example**: Event system

```typescript
type Listener<T> = (event: T) => void

class EventEmitter<T> {
  private listeners: Set<Listener<T>> = new Set()

  subscribe(listener: Listener<T>) {
    this.listeners.add(listener)
    return () => this.listeners.delete(listener)
  }

  emit(event: T) {
    this.listeners.forEach(listener => listener(event))
  }
}
```

### Command Pattern
**When**: Encapsulating requests as objects
**Example**: Undo/redo functionality

```typescript
interface Command {
  execute(): void
  undo(): void
}

class CommandHistory {
  private history: Command[] = []
  private position = -1

  execute(command: Command) {
    command.execute()
    this.history = this.history.slice(0, this.position + 1)
    this.history.push(command)
    this.position++
  }

  undo() {
    if (this.position >= 0) {
      this.history[this.position].undo()
      this.position--
    }
  }

  redo() {
    if (this.position < this.history.length - 1) {
      this.position++
      this.history[this.position].execute()
    }
  }
}
```

---

## When to Use Each Pattern

| Situation | Recommended Pattern |
|-----------|-------------------|
| Multiple object types with same interface | Factory |
| Complex object construction | Builder |
| Single shared resource | Singleton |
| Integrating third-party code | Adapter |
| Adding cross-cutting concerns | Decorator |
| Simplifying complex APIs | Facade |
| Swappable algorithms | Strategy |
| Event-driven updates | Observer |
| Reversible operations | Command |
