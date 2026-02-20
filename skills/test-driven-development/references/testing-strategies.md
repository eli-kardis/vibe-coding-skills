# Testing Strategies & Framework Integration

프레임워크별 TDD 전략, 테스트 인프라 구성, CI/CD 통합 가이드.

---

## Testing Pyramid

```
        /  E2E  \          적은 수, 느림, 높은 신뢰도
       /----------\
      / Integration \      중간 수, 중간 속도
     /----------------\
    /    Unit Tests     \   많은 수, 빠름, 낮은 비용
   /--------------------\
```

### 권장 비율

| 테스트 유형 | 비율 | 실행 시간 | 용도 |
|------------|:----:|:---------:|------|
| Unit | 70% | < 1초/개 | 순수 로직, 유틸, 변환 |
| Integration | 20% | < 5초/개 | API, DB, 컴포넌트 상호작용 |
| E2E | 10% | < 30초/개 | 핵심 사용자 플로우 |

---

## Vitest 설정 및 패턴

### 프로젝트 설정

```typescript
// vitest.config.ts
import { defineConfig } from 'vitest/config';
import path from 'path';

export default defineConfig({
  test: {
    globals: true,
    environment: 'node', // 또는 'jsdom' for UI
    include: ['**/*.{test,spec}.{ts,tsx}'],
    exclude: ['node_modules', '.next', 'e2e'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'html', 'lcov'],
      exclude: ['**/*.d.ts', '**/*.config.*', '**/types/**'],
      thresholds: {
        branches: 80,
        functions: 80,
        lines: 80,
        statements: 80,
      },
    },
    setupFiles: ['./test/setup.ts'],
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
});
```

### 테스트 유틸리티 설정

```typescript
// test/setup.ts
import { afterEach, vi } from 'vitest';

// 각 테스트 후 자동 정리
afterEach(() => {
  vi.restoreAllMocks();
});

// 전역 테스트 유틸리티
export function createTestContext() {
  return {
    now: new Date('2026-01-15T09:00:00Z'),
    userId: 'test-user-id',
  };
}
```

### 시간 제어

```typescript
import { vi, beforeEach, afterEach } from 'vitest';

beforeEach(() => {
  vi.useFakeTimers();
  vi.setSystemTime(new Date('2026-01-15T09:00:00Z'));
});

afterEach(() => {
  vi.useRealTimers();
});

test('token expires after 1 hour', () => {
  const token = createToken();
  expect(token.isValid()).toBe(true);

  vi.advanceTimersByTime(60 * 60 * 1000 + 1); // 1시간 + 1ms

  expect(token.isValid()).toBe(false);
});
```

---

## Next.js App Router 테스트 전략

### Server Component 테스트

```typescript
// app/users/[id]/page.tsx
export default async function UserPage({ params }: Props) {
  const { id } = await params;
  const user = await getUser(id);
  if (!user) notFound();
  return <UserProfile user={user} />;
}

// 테스트: 서버 컴포넌트는 함수로 테스트
test('renders user data', async () => {
  // Given
  vi.mocked(getUser).mockResolvedValue(buildUser({ name: 'Alice' }));

  // When
  const result = await UserPage({ params: Promise.resolve({ id: '1' }) });

  // Then: JSX 구조 검증
  expect(result).toBeTruthy();
});
```

### Server Action 테스트

```typescript
// app/actions/createUser.ts
'use server';
export async function createUser(formData: FormData) {
  const name = formData.get('name') as string;
  if (!name?.trim()) return { error: 'Name required' };

  const user = await db.user.create({ data: { name } });
  revalidatePath('/users');
  return { success: true, user };
}

// 테스트
test('validates required name', async () => {
  const formData = new FormData();
  formData.set('name', '');

  const result = await createUser(formData);

  expect(result).toEqual({ error: 'Name required' });
});

test('creates user with valid data', async () => {
  const formData = new FormData();
  formData.set('name', 'Alice');

  const result = await createUser(formData);

  expect(result.success).toBe(true);
  expect(result.user.name).toBe('Alice');
});
```

### API Route 테스트

```typescript
// app/api/users/route.ts
export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const page = Number(searchParams.get('page') ?? '1');
  const users = await getUsers({ page, limit: 20 });
  return Response.json(users);
}

// 테스트
test('returns paginated users', async () => {
  const request = new Request('http://localhost/api/users?page=2');
  const response = await GET(request);
  const data = await response.json();

  expect(response.status).toBe(200);
  expect(data.page).toBe(2);
  expect(data.items).toHaveLength(20);
});
```

---

## React Component 테스트 (Testing Library)

### 설정

```typescript
// vitest.config.ts (UI 테스트용)
test: {
  environment: 'jsdom',
  setupFiles: ['./test/setup-ui.ts'],
}

// test/setup-ui.ts
import '@testing-library/jest-dom/vitest';
import { cleanup } from '@testing-library/react';
import { afterEach } from 'vitest';

afterEach(cleanup);
```

### 컴포넌트 TDD 사이클

```typescript
// RED: 실패하는 테스트 먼저
test('displays error when email is invalid', async () => {
  const user = userEvent.setup();
  render(<LoginForm />);

  await user.type(screen.getByLabelText('Email'), 'invalid');
  await user.click(screen.getByRole('button', { name: '로그인' }));

  expect(screen.getByRole('alert')).toHaveTextContent('올바른 이메일을 입력하세요');
});

// GREEN: 최소한의 구현
function LoginForm() {
  const [error, setError] = useState('');

  function handleSubmit(e: FormEvent) {
    e.preventDefault();
    const form = new FormData(e.currentTarget as HTMLFormElement);
    const email = form.get('email') as string;
    if (!email.includes('@')) {
      setError('올바른 이메일을 입력하세요');
      return;
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <label htmlFor="email">Email</label>
      <input id="email" name="email" />
      <button type="submit">로그인</button>
      {error && <div role="alert">{error}</div>}
    </form>
  );
}
```

### 셀렉터 우선순위

```typescript
// 1순위: Role (가장 접근성 친화적)
screen.getByRole('button', { name: '제출' });
screen.getByRole('heading', { level: 1 });

// 2순위: Label
screen.getByLabelText('이메일');

// 3순위: Text
screen.getByText('환영합니다');

// 4순위: TestId (최후의 수단)
screen.getByTestId('custom-component');
```

---

## Playwright E2E 테스트

### TDD with E2E

```typescript
// e2e/auth.spec.ts
test('user can sign up and log in', async ({ page }) => {
  // Given
  const email = `test-${Date.now()}@example.com`;

  // When: 회원가입
  await page.goto('/signup');
  await page.getByLabel('이메일').fill(email);
  await page.getByLabel('비밀번호').fill('secure-password-123');
  await page.getByRole('button', { name: '가입하기' }).click();

  // Then: 대시보드로 리다이렉트
  await expect(page).toHaveURL('/dashboard');
  await expect(page.getByText('환영합니다')).toBeVisible();
});
```

### Page Object Model

```typescript
// e2e/pages/login.page.ts
export class LoginPage {
  constructor(private page: Page) {}

  async goto() {
    await this.page.goto('/login');
  }

  async login(email: string, password: string) {
    await this.page.getByLabel('이메일').fill(email);
    await this.page.getByLabel('비밀번호').fill(password);
    await this.page.getByRole('button', { name: '로그인' }).click();
  }

  async expectError(message: string) {
    await expect(this.page.getByRole('alert')).toContainText(message);
  }
}

// 테스트에서 사용
test('shows error for invalid credentials', async ({ page }) => {
  const loginPage = new LoginPage(page);
  await loginPage.goto();
  await loginPage.login('wrong@email.com', 'wrong');
  await loginPage.expectError('이메일 또는 비밀번호가 올바르지 않습니다');
});
```

---

## Supabase 테스트 전략

### DB 테스트 격리

```typescript
// test/helpers/db.ts
import { createClient } from '@supabase/supabase-js';

const supabase = createClient(
  process.env.SUPABASE_URL!,
  process.env.SUPABASE_SERVICE_ROLE_KEY!,
);

export async function cleanupTestData(prefix: string) {
  await supabase.from('users').delete().like('email', `${prefix}%`);
}

export function testEmail() {
  return `test-${Date.now()}@example.com`;
}
```

### RLS 정책 테스트

```typescript
test('user can only read own data', async () => {
  const userA = await createTestUser('user-a@test.com');
  const userB = await createTestUser('user-b@test.com');

  // userA로 인증된 클라이언트
  const clientA = createAuthenticatedClient(userA.token);

  // userA의 데이터만 조회 가능
  const { data } = await clientA.from('profiles').select('*');
  expect(data).toHaveLength(1);
  expect(data![0].email).toBe('user-a@test.com');
});
```

---

## CI/CD 통합

### GitHub Actions

```yaml
# .github/workflows/test.yml
name: Tests
on: [push, pull_request]

jobs:
  unit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm test --coverage
      - uses: codecov/codecov-action@v4

  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: pnpm install --frozen-lockfile
      - run: pnpm exec playwright install --with-deps
      - run: pnpm build
      - run: pnpm exec playwright test
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: playwright-report
          path: playwright-report/
```

### 커버리지 임계값

| 지표 | 최소 기준 | 권장 기준 |
|------|:---------:|:---------:|
| Statements | 70% | 85% |
| Branches | 70% | 80% |
| Functions | 70% | 85% |
| Lines | 70% | 85% |

---

## 테스트 성능 최적화

### 병렬 실행

```typescript
// vitest.config.ts
test: {
  pool: 'forks',        // 프로세스 격리
  poolOptions: {
    forks: {
      maxForks: 4,       // CPU 코어 수에 맞춤
    },
  },
  fileParallelism: true, // 파일 간 병렬
}
```

### 느린 테스트 진단

```bash
# 가장 느린 테스트 10개 찾기
npx vitest run --reporter=verbose 2>&1 | sort -t'(' -k2 -rn | head -10

# 특정 파일만 실행
npx vitest run src/utils/
```

### 테스트 실행 시간 기준

| 레벨 | 단일 테스트 | 전체 스위트 |
|------|:---------:|:---------:|
| 빠름 | < 50ms | < 30초 |
| 보통 | 50-200ms | 30초-2분 |
| 느림 | > 200ms | > 2분 |

느린 테스트는 원인 분석 후 최적화 또는 분리 필요.

---

## Snapshot Testing

### 적합한 사용 사례

```typescript
// Good: 복잡한 데이터 구조
test('generates correct schema', () => {
  const schema = generateJsonLdSchema(buildProduct());
  expect(schema).toMatchSnapshot();
});

// Good: 에러 메시지 형식
test('formats validation errors', () => {
  const errors = validate({ email: '', name: '' });
  expect(errors).toMatchInlineSnapshot(`
    [
      "Email is required",
      "Name is required",
    ]
  `);
});
```

### 부적합한 사용 사례

```typescript
// Bad: 전체 컴포넌트 스냅샷 → 깨지기 쉬움
test('renders correctly', () => {
  const { container } = render(<ComplexPage />);
  expect(container).toMatchSnapshot(); // 변경마다 업데이트 필요
});
```

---

## Property-Based Testing

랜덤 입력으로 속성(property)을 검증. 엣지 케이스 자동 발견.

```typescript
import { test, fc } from '@fast-check/vitest';

test.prop([fc.integer(), fc.integer()])('addition is commutative', (a, b) => {
  expect(add(a, b)).toBe(add(b, a));
});

test.prop([fc.string()])('encode then decode returns original', (str) => {
  expect(decode(encode(str))).toBe(str);
});

test.prop([fc.array(fc.integer())])('sort is idempotent', (arr) => {
  const sorted = sort(arr);
  expect(sort(sorted)).toEqual(sorted);
});
```

---

## Mutation Testing

테스트의 품질을 검증. 코드를 변형(mutate)하고 테스트가 잡아내는지 확인.

```bash
# Stryker 설치 및 실행
npx stryker init
npx stryker run
```

### 변형 점수 기준

| 점수 | 품질 |
|:----:|------|
| 90%+ | 우수 |
| 80-89% | 양호 |
| 70-79% | 보통 |
| < 70% | 개선 필요 |

---

## 트러블슈팅

| 문제 | 원인 | 해결 |
|------|------|------|
| 테스트 간 상태 공유 | 전역 변수, DB 미정리 | beforeEach 정리, 격리 |
| 시간 의존 테스트 flaky | Date.now() 사용 | vi.useFakeTimers() |
| 환경별 실패 | CI/로컬 차이 | Docker, env 통일 |
| import 에러 | 경로 alias 미설정 | vitest.config resolve.alias |
| JSX 에러 | environment 설정 | jsdom 설정 |
