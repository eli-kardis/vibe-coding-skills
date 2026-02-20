# TDD Patterns & Advanced Techniques

실전 TDD에서 자주 등장하는 패턴과 고급 테크닉. Red-Green-Refactor의 기본을 넘어서.

---

## Pattern 1: Triangulation (삼각측량)

하나의 테스트로는 구현이 하드코딩될 수 있다. 여러 테스트로 일반화를 강제한다.

### Before (하드코딩 위험)

```typescript
// 테스트 1개만 있으면 이렇게 구현할 수 있음
test('adds two numbers', () => {
  expect(add(1, 2)).toBe(3);
});

// 하드코딩된 구현
function add(a: number, b: number) {
  return 3; // 테스트 통과하지만 잘못됨
}
```

### After (삼각측량 적용)

```typescript
test('adds 1 and 2', () => {
  expect(add(1, 2)).toBe(3);
});

test('adds 3 and 4', () => {
  expect(add(3, 4)).toBe(7);
});

test('adds negative numbers', () => {
  expect(add(-1, -2)).toBe(-3);
});

// 하드코딩 불가능 → 진짜 구현 강제
function add(a: number, b: number) {
  return a + b;
}
```

### 적용 기준

| 상황 | 삼각측량 필요? |
|------|:-------------:|
| 단순 연산/변환 | ✅ 2-3개 |
| 비즈니스 로직 | ✅ 경계값 포함 3-5개 |
| 에러 핸들링 | ✅ 정상/에러 각 1개+ |
| 통합 테스트 | ❌ 시나리오 다양성으로 충분 |

---

## Pattern 2: Transformation Priority Premise (TPP)

Kent Beck & Robert Martin의 변환 우선순위. 간단한 변환부터 적용하여 구현을 점진적으로 일반화.

### 변환 우선순위 (낮은 번호 = 먼저 적용)

| # | 변환 | 예시 |
|---|------|------|
| 1 | {} → nil | 아무것도 없음 → null 반환 |
| 2 | nil → constant | null → 고정값 |
| 3 | constant → variable | 고정값 → 변수 |
| 4 | unconditional → conditional | 무조건 → if 분기 |
| 5 | scalar → collection | 단일값 → 배열/리스트 |
| 6 | statement → recursion | 문장 → 재귀 |
| 7 | value → mutated value | 불변 → 가변 |

### 실전 예시: FizzBuzz TDD

```typescript
// Step 1: nil → constant
test('returns "1" for 1', () => {
  expect(fizzBuzz(1)).toBe('1');
});
// 구현: return '1';

// Step 2: constant → variable (TPP #3)
test('returns "2" for 2', () => {
  expect(fizzBuzz(2)).toBe('2');
});
// 구현: return String(n);

// Step 3: unconditional → conditional (TPP #4)
test('returns "Fizz" for 3', () => {
  expect(fizzBuzz(3)).toBe('Fizz');
});
// 구현: if (n % 3 === 0) return 'Fizz'; return String(n);

// Step 4: 더 많은 conditional
test('returns "Buzz" for 5', () => {
  expect(fizzBuzz(5)).toBe('Buzz');
});

test('returns "FizzBuzz" for 15', () => {
  expect(fizzBuzz(15)).toBe('FizzBuzz');
});
```

---

## Pattern 3: Test Data Builders

복잡한 객체 생성을 간결하게. 테스트의 의도를 명확히.

### Before (장황한 테스트 데이터)

```typescript
test('premium user gets discount', () => {
  const user = {
    id: '1',
    name: 'Test',
    email: 'test@test.com',
    plan: 'premium',
    createdAt: new Date(),
    updatedAt: new Date(),
    preferences: { theme: 'dark', language: 'ko' },
    subscription: { status: 'active', expiresAt: new Date('2026-12-31') },
  };
  expect(calculateDiscount(user)).toBe(0.2);
});
```

### After (Builder 패턴)

```typescript
// test/builders/user.ts
function buildUser(overrides: Partial<User> = {}): User {
  return {
    id: crypto.randomUUID(),
    name: 'Test User',
    email: 'test@test.com',
    plan: 'free',
    createdAt: new Date(),
    updatedAt: new Date(),
    preferences: { theme: 'light', language: 'ko' },
    subscription: { status: 'active', expiresAt: new Date('2026-12-31') },
    ...overrides,
  };
}

// 테스트에서: 관련 속성만 명시
test('premium user gets 20% discount', () => {
  const user = buildUser({ plan: 'premium' });
  expect(calculateDiscount(user)).toBe(0.2);
});

test('free user gets no discount', () => {
  const user = buildUser({ plan: 'free' });
  expect(calculateDiscount(user)).toBe(0);
});
```

### 중첩 Builder

```typescript
function buildOrder(overrides: Partial<Order> = {}): Order {
  return {
    id: crypto.randomUUID(),
    user: buildUser(),
    items: [buildOrderItem()],
    status: 'pending',
    total: 10000,
    ...overrides,
  };
}

function buildOrderItem(overrides: Partial<OrderItem> = {}): OrderItem {
  return {
    productId: crypto.randomUUID(),
    name: 'Test Product',
    quantity: 1,
    price: 10000,
    ...overrides,
  };
}
```

---

## Pattern 4: Sociable vs Solitary Tests

### Solitary (격리된 단위 테스트)

외부 의존성을 모두 대체. 순수 로직 테스트에 적합.

```typescript
test('calculateTotal applies tax', () => {
  // 외부 의존성 없이 순수 함수 테스트
  const items = [{ price: 1000, quantity: 2 }];
  expect(calculateTotal(items, { taxRate: 0.1 })).toBe(2200);
});
```

### Sociable (협력 테스트)

실제 의존성과 함께 테스트. 통합 검증에 적합.

```typescript
test('order service creates order with correct total', async () => {
  // 실제 DB 사용 (test container 또는 in-memory)
  const orderService = new OrderService(testDb);
  const order = await orderService.create({
    userId: testUser.id,
    items: [{ productId: 'prod-1', quantity: 2 }],
  });

  expect(order.total).toBe(2200);
  expect(order.status).toBe('pending');
});
```

### 선택 기준

| 상황 | 선택 | 이유 |
|------|------|------|
| 순수 함수 | Solitary | 의존성 없음 |
| 비즈니스 로직 | Solitary | 빠르고 안정적 |
| DB 쿼리 | Sociable | 실제 DB 동작 검증 |
| API 통합 | Sociable | 실제 HTTP 검증 |
| UI 컴포넌트 | Sociable | 렌더링 결과 검증 |

---

## Pattern 5: Given-When-Then (GWT)

BDD 스타일 구조화. 테스트 가독성 극대화.

```typescript
describe('Shopping Cart', () => {
  describe('when adding items', () => {
    test('increases total by item price', () => {
      // Given
      const cart = new ShoppingCart();
      const item = buildProduct({ price: 5000 });

      // When
      cart.add(item);

      // Then
      expect(cart.total).toBe(5000);
    });

    test('increases quantity for duplicate items', () => {
      // Given
      const cart = new ShoppingCart();
      const item = buildProduct({ id: 'abc', price: 5000 });

      // When
      cart.add(item);
      cart.add(item);

      // Then
      expect(cart.itemCount).toBe(1);
      expect(cart.getItem('abc')?.quantity).toBe(2);
    });
  });
});
```

---

## Pattern 6: Walking Skeleton

전체 시스템을 관통하는 최소한의 E2E 테스트부터 시작.

### 순서

1. 가장 단순한 E2E 시나리오 작성
2. 전체 인프라 구축 (DB, API, UI)
3. 테스트 통과시키기
4. 점진적으로 기능 추가

```typescript
// 1단계: 가장 단순한 Walking Skeleton
test('user can create and view a todo', async ({ page }) => {
  await page.goto('/');
  await page.fill('[data-testid="todo-input"]', 'Buy milk');
  await page.click('[data-testid="add-button"]');
  await expect(page.locator('[data-testid="todo-list"]')).toContainText('Buy milk');
});
```

### Walking Skeleton의 가치

| 이점 | 설명 |
|------|------|
| 조기 통합 | 컴포넌트 간 연결 문제 조기 발견 |
| 배포 파이프라인 | CI/CD를 처음부터 구축 |
| 진행률 측정 | 실제 동작하는 소프트웨어로 측정 |
| 리스크 감소 | "나중에 합치면 돼" 사고방식 방지 |

---

## Pattern 7: Parameterized Tests

동일 로직, 다양한 입력 데이터를 효율적으로 테스트.

```typescript
// Vitest
describe.each([
  { input: '',           expected: false, desc: 'empty string' },
  { input: 'test',       expected: false, desc: 'no @ symbol' },
  { input: 'test@',      expected: false, desc: 'no domain' },
  { input: 'test@a.com', expected: true,  desc: 'valid email' },
  { input: 'a@b.c',      expected: true,  desc: 'minimal valid' },
])('isValidEmail("$input") → $expected ($desc)', ({ input, expected }) => {
  test(`returns ${expected}`, () => {
    expect(isValidEmail(input)).toBe(expected);
  });
});
```

### 주의: 매개변수화 과용 금지

```typescript
// Bad: 너무 복잡한 매개변수화 → 가독성 저하
describe.each(complexMatrix)('...', (params) => {
  // 뭘 테스트하는지 한눈에 안 보임
});

// Good: 단순한 입력-출력 매핑에만 사용
// 복잡한 시나리오는 개별 테스트로 분리
```

---

## Pattern 8: Contract Tests

외부 서비스와의 계약을 검증. API 변경 시 조기 감지.

```typescript
// API 계약 테스트
describe('User API Contract', () => {
  test('GET /api/users/:id returns expected shape', async () => {
    const response = await fetch('/api/users/1');
    const data = await response.json();

    // 구조 검증 (값이 아닌 타입/존재 여부)
    expect(data).toMatchObject({
      id: expect.any(String),
      name: expect.any(String),
      email: expect.stringMatching(/@/),
      createdAt: expect.any(String),
    });
  });

  test('POST /api/users validates required fields', async () => {
    const response = await fetch('/api/users', {
      method: 'POST',
      body: JSON.stringify({}),
    });
    expect(response.status).toBe(400);
  });
});
```

---

## Pattern 9: Test Doubles 선택 가이드

| Test Double | 용도 | 사용 시기 |
|-------------|------|----------|
| **Stub** | 고정 반환값 | 외부 서비스 응답 시뮬레이션 |
| **Spy** | 호출 기록 | "이 함수가 호출되었는가?" |
| **Mock** | 기대값 설정 | 복잡한 상호작용 검증 |
| **Fake** | 간단한 구현 | In-memory DB, 가짜 API |
| **Dummy** | 자리 채우기 | 필요하지만 사용 안 하는 매개변수 |

### 우선순위: Fake > Stub > Spy > Mock

```typescript
// Best: Fake (실제처럼 동작하는 간단한 구현)
class FakeUserRepository implements UserRepository {
  private users = new Map<string, User>();

  async findById(id: string) {
    return this.users.get(id) ?? null;
  }

  async save(user: User) {
    this.users.set(user.id, user);
    return user;
  }
}

// Good: Stub (고정 응답)
const getUser = vi.fn().mockResolvedValue({ id: '1', name: 'Test' });

// Acceptable: Spy (호출 추적)
const sendEmail = vi.fn();
await registerUser(data);
expect(sendEmail).toHaveBeenCalledWith(data.email);

// Last resort: Mock (복잡한 상호작용)
// 정말 필요할 때만 사용
```

---

## TDD와 아키텍처 패턴

### Hexagonal Architecture와 TDD

```
  [테스트] → [포트(인터페이스)]
                  ↓
  [실제 구현] ← [어댑터]
  [Fake 구현] ← [어댑터]
```

```typescript
// 포트 정의
interface PaymentGateway {
  charge(amount: number, token: string): Promise<PaymentResult>;
}

// 테스트에서: Fake 사용
class FakePaymentGateway implements PaymentGateway {
  async charge(amount: number, token: string) {
    if (token === 'invalid') throw new Error('Invalid token');
    return { success: true, transactionId: 'fake-tx-' + Date.now() };
  }
}

// 프로덕션에서: 실제 구현
class StripePaymentGateway implements PaymentGateway {
  async charge(amount: number, token: string) {
    return stripe.charges.create({ amount, source: token });
  }
}
```

---

## Anti-patterns (피해야 할 테스트 패턴)

| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| Ice Cream Cone | E2E 많고 단위 적음 | Testing Pyramid 따르기 |
| Slow Tests | 피드백 루프 지연 | Fake/Stub 활용, 병렬 실행 |
| Flaky Tests | 비결정적 결과 | 외부 의존성 제거, 시간 고정 |
| Test Duplication | 동일 행동 중복 테스트 | 단일 책임 테스트 |
| Implementation Testing | 구현 세부사항 테스트 | 행동/결과 테스트 |
| God Test | 한 테스트에 다수 검증 | 테스트 분리 |
| Conditional Tests | if/else가 있는 테스트 | 시나리오별 분리 |

---

## 검증 체크리스트

| # | 항목 | 기준 |
|---|------|------|
| 1 | 삼각측량 | 핵심 로직에 2+ 테스트 |
| 2 | Builder 패턴 | 3+ 속성 객체에 적용 |
| 3 | GWT 구조 | 모든 테스트에 Given/When/Then |
| 4 | Test Double 선택 | Fake 우선, Mock 최소화 |
| 5 | 매개변수화 | 입출력 매핑에 활용 |
| 6 | Walking Skeleton | 프로젝트 초기에 E2E 1개 |
| 7 | 계약 테스트 | 외부 API에 구조 검증 |
