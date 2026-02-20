# Verification Strategies

Ralph의 작업 완료 검증 전략, 증거 수집, 품질 보증, Architect 리뷰 프로토콜.

---

## 검증 계층 구조

### 4단계 검증 피라미드

```
          ┌─────────┐
          │Architect│  Level 4: 인간적 판단
          │ Review  │  (코드 품질, 설계 적합성)
          ├─────────┤
          │ 통합    │  Level 3: 시스템 수준
          │ 테스트  │  (E2E, API, 데이터 흐름)
       ├──┴─────────┴──┤
       │  단위 테스트   │  Level 2: 함수 수준
       │  + 린트        │  (로직, 타입, 스타일)
    ├──┴───────────────┴──┤
    │    빌드 + 타입 체크   │  Level 1: 기본 유효성
    │                      │  (컴파일, 의존성)
    └──────────────────────┘
```

### 레벨별 검증 내용

| Level | 검증 항목 | 명령어 | 통과 기준 | 필수 |
|:-----:|----------|--------|----------|:----:|
| 1 | 빌드 | `npm run build` | exit code 0 | Yes |
| 1 | 타입 체크 | `npx tsc --noEmit` | 0 errors | Yes |
| 2 | 단위 테스트 | `npm test -- --run` | 100% pass | Yes |
| 2 | 린트 | `npx eslint src/ --quiet` | 0 errors | Yes |
| 3 | 통합 테스트 | `npm run test:e2e` | 100% pass | 상황별 |
| 4 | Architect | 코드 리뷰 에이전트 | APPROVED | Yes |

---

## Level 1: 빌드 검증

### 빌드 성공 확인

```bash
# 기본 빌드
npm run build 2>&1

# 결과 해석
# exit code 0: 성공
# exit code 1: 실패 → 에러 메시지 분석

# TypeScript 에러만 추출
npm run build 2>&1 | grep "error TS"

# 에러 수 카운트
npm run build 2>&1 | grep -c "error TS"
```

### 빌드 에러 분류

```
Category 1: 타입 에러 (TS2xxx)
  - TS2322: 타입 불일치
  - TS2339: 프로퍼티 미존재
  - TS2345: 인자 타입 불일치
  → 해결: 타입 수정, 타입 가드 추가

Category 2: 모듈 에러 (TS2307, TS2792)
  - 모듈 미발견
  - import 경로 오류
  → 해결: 경로 수정, 의존성 설치

Category 3: 구문 에러
  - 예상치 못한 토큰
  - JSX 오류
  → 해결: 문법 수정

Category 4: Next.js 특정 에러
  - 서버/클라이언트 경계 위반
  - 동적 라우트 타입
  → 해결: 'use client' 추가, generateStaticParams
```

### 빌드 출력물 검증

```bash
# .next 디렉토리 존재 확인
ls -la .next/ 2>/dev/null

# 번들 크기 확인
du -sh .next/static/chunks/ 2>/dev/null

# 페이지 생성 확인
find .next/server/app -name "*.html" -o -name "*.rsc" 2>/dev/null | head -20
```

---

## Level 2: 코드 품질 검증

### 테스트 실행 및 해석

```bash
# Vitest 실행
npx vitest run 2>&1

# 특정 파일만
npx vitest run src/lib/utils.test.ts 2>&1

# 커버리지 포함
npx vitest run --coverage 2>&1

# 결과 해석
# Tests: 15 passed, 2 failed, 17 total
# → 2개 실패: 원인 분석 필요
```

### 테스트 실패 진단

```
실패 유형 분류:

1. Assertion 실패
  Expected: "hello"
  Received: "Hello"
  → 로직 수정 또는 테스트 수정

2. 타임아웃
  Timeout - Async callback was not invoked within 5000ms
  → 비동기 처리 확인, 타임아웃 증가

3. Import 에러
  Cannot find module '@/lib/utils'
  → 경로 확인, tsconfig paths 확인

4. Mock 관련
  TypeError: fetch is not a function
  → vi.mock() 설정 확인

5. 환경 의존
  ReferenceError: document is not defined
  → jsdom 환경 설정, SSR 분기
```

### ESLint 검증

```bash
# 에러만 확인
npx eslint src/ --quiet 2>&1

# 자동 수정 가능한 것들
npx eslint src/ --fix --quiet 2>&1

# 특정 규칙 확인
npx eslint src/ --rule '{"no-unused-vars": "error"}' --quiet 2>&1
```

---

## Level 3: 통합 검증

### API 엔드포인트 테스트

```typescript
// tests/api/projects.test.ts
import { describe, it, expect } from 'vitest';

describe('GET /api/projects', () => {
  it('should return 401 without auth', async () => {
    const response = await fetch('http://localhost:3000/api/projects');
    expect(response.status).toBe(401);
  });

  it('should return projects for authenticated user', async () => {
    const response = await fetch('http://localhost:3000/api/projects', {
      headers: {
        Authorization: `Bearer ${testToken}`,
      },
    });
    expect(response.status).toBe(200);
    const data = await response.json();
    expect(data.data).toBeInstanceOf(Array);
  });

  it('should support pagination', async () => {
    const response = await fetch(
      'http://localhost:3000/api/projects?page=1&limit=5',
      { headers: { Authorization: `Bearer ${testToken}` } },
    );
    const data = await response.json();
    expect(data.pagination.limit).toBe(5);
    expect(data.data.length).toBeLessThanOrEqual(5);
  });
});
```

### E2E 테스트 (Playwright)

```typescript
// tests/e2e/project-crud.spec.ts
import { test, expect } from '@playwright/test';

test.describe('프로젝트 CRUD', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
    await page.fill('[name="email"]', 'test@example.com');
    await page.fill('[name="password"]', 'password123');
    await page.click('button[type="submit"]');
    await page.waitForURL('/dashboard');
  });

  test('프로젝트 생성', async ({ page }) => {
    await page.goto('/projects');
    await page.click('button:has-text("새 프로젝트")');
    await page.fill('[name="name"]', '테스트 프로젝트');
    await page.click('button:has-text("만들기")');

    await expect(page.locator('text=테스트 프로젝트')).toBeVisible();
  });

  test('프로젝트 수정', async ({ page }) => {
    await page.goto('/projects');
    await page.click('text=테스트 프로젝트');
    await page.click('button:has-text("수정")');
    await page.fill('[name="name"]', '수정된 프로젝트');
    await page.click('button:has-text("저장")');

    await expect(page.locator('text=수정된 프로젝트')).toBeVisible();
  });

  test('프로젝트 삭제', async ({ page }) => {
    await page.goto('/projects');
    await page.click('text=수정된 프로젝트');
    await page.click('button:has-text("삭제")');
    await page.click('button:has-text("확인")');  // 확인 다이얼로그

    await expect(page.locator('text=수정된 프로젝트')).not.toBeVisible();
  });
});
```

---

## Level 4: Architect 리뷰

### 리뷰 요청 형식

```
VERIFY COMPLETION:

Original task: {원래 요구사항}

What was implemented:
  - {파일 1}: {변경 내용}
  - {파일 2}: {변경 내용}
  - {파일 3}: {변경 내용}

Evidence:
  - Build: PASS (exit code 0)
  - TypeScript: 0 errors
  - Tests: {N}/{N} passing
  - ESLint: 0 errors

Files changed:
  - {파일 목록}

Please verify:
  1. Does this FULLY address the original request?
  2. Any obvious bugs or security issues?
  3. Code quality acceptable?
  4. Missing edge cases?
  5. Performance concerns?

Return: APPROVED | CONDITIONAL(conditions) | REJECTED(reasons)
```

### Architect 판정 기준

```
APPROVED 기준:
  □ 원래 요구사항 100% 충족
  □ 보안 취약점 없음
  □ 성능 문제 없음
  □ 기존 패턴/컨벤션 준수
  □ 적절한 에러 핸들링
  □ 테스트 커버리지 충분

CONDITIONAL 기준:
  □ 핵심 기능 구현 완료
  □ Minor 이슈 1-3개 (수정 후 자동 승인)
  □ 테스트 추가 필요 (1-2개)

REJECTED 기준:
  □ 요구사항 미충족
  □ 보안 취약점 발견
  □ 아키텍처 위반
  □ 테스트 부재
  □ 빌드/타입 에러
```

### 피드백 처리

```
Architect 피드백 구조:

1. 판정: CONDITIONAL
2. 수정 필수 사항:
   - [파일:줄] 설명 + 수정 방향
3. 수정 권장 사항:
   - [파일:줄] 설명
4. 승인 조건:
   - 필수 사항 수정 후 빌드 + 테스트 통과

Ralph 처리:
  1. 필수 사항 수정
  2. 빌드 + 테스트 재실행
  3. Architect에 재검증 요청
  4. APPROVED 시 종료
```

---

## 증거 수집 프로토콜

### 증거 유형

```
1. 빌드 증거
   - npm run build 출력 (마지막 10줄)
   - exit code
   - 빌드 시간

2. 테스트 증거
   - 테스트 결과 요약 (pass/fail/skip)
   - 실패한 테스트 상세
   - 커버리지 (선택)

3. 정적 분석 증거
   - TypeScript 에러 수
   - ESLint 에러/경고 수
   - 번들 크기

4. 기능 증거
   - 스크린샷 (UI 변경 시)
   - API 응답 예시
   - 데이터베이스 상태
```

### 증거 저장 형식

```markdown
## Evidence Log

### Build
```
$ npm run build
...
Route (app)                              Size     First Load JS
├ ○ /                                    5.2 kB         87.4 kB
├ ○ /about                               142 B         78.4 kB
...
✓ Compiled successfully
Exit code: 0
```

### TypeScript
```
$ npx tsc --noEmit
No errors found.
```

### Tests
```
$ npx vitest run
✓ src/lib/utils.test.ts (5 tests) 12ms
✓ src/lib/validators.test.ts (8 tests) 23ms
✓ src/components/form.test.tsx (4 tests) 45ms

Test Files  3 passed (3)
Tests      17 passed (17)
```

### ESLint
```
$ npx eslint src/ --quiet
No warnings or errors.
```
```

---

## 검증 실패 시 전략

### 실패 유형별 대응

| 실패 유형 | 심각도 | 대응 |
|----------|:------:|------|
| 빌드 실패 | Critical | 즉시 수정, 다음 사이클 |
| 타입 에러 | Critical | 타입 수정/추가 |
| 테스트 실패 | High | 실패 원인 분석 → 코드 또는 테스트 수정 |
| 린트 에러 | Medium | --fix 시도 → 수동 수정 |
| Architect 거절 | High | 피드백 기반 수정 |
| 성능 저하 | Medium | 프로파일링 → 최적화 |

### 롤백 전략

```
롤백 시점 판단:
  1. 수정 후 기존 테스트 깨짐 → 수정 롤백
  2. 빌드 성공 → 실패로 변경 → 마지막 성공 상태로 롤백
  3. 3사이클 연속 악화 → 초기 상태로 롤백 후 재설계

롤백 방법:
  1. Git 기반: git stash / git checkout
  2. 파일 기반: 수정 전 내용 기억 → Edit으로 복원
  3. 증분 기반: 마지막 성공 사이클의 변경만 유지

롤백 후 행동:
  1. 원인 분석 (왜 롤백이 필요했나)
  2. 다른 접근 방식 계획
  3. 작은 단위로 분할하여 재시도
```

---

## 자동 검증 스크립트

### 통합 검증 스크립트

```bash
#!/bin/bash
# verify.sh - Ralph 통합 검증

set -e

echo "=== Level 1: Build ==="
npm run build 2>&1 | tail -5
echo "Build: PASS"

echo ""
echo "=== Level 1: TypeScript ==="
TS_ERRORS=$(npx tsc --noEmit 2>&1 | grep -c "error TS" || true)
echo "TypeScript errors: $TS_ERRORS"
if [ "$TS_ERRORS" -gt 0 ]; then
  echo "TypeScript: FAIL"
  exit 1
fi
echo "TypeScript: PASS"

echo ""
echo "=== Level 2: Tests ==="
npx vitest run 2>&1 | tail -5
echo "Tests: PASS"

echo ""
echo "=== Level 2: ESLint ==="
LINT_ERRORS=$(npx eslint src/ --quiet 2>&1 | grep -c "error" || true)
echo "ESLint errors: $LINT_ERRORS"
if [ "$LINT_ERRORS" -gt 0 ]; then
  echo "ESLint: FAIL"
  exit 1
fi
echo "ESLint: PASS"

echo ""
echo "=== ALL CHECKS PASSED ==="
```

### 빠른 검증 (사이클 간)

```bash
# 빠른 타입 체크 + 관련 테스트만
npx tsc --noEmit && npx vitest run --changed 2>&1
```

---

## 트러블슈팅

| 문제 | 원인 | 해결 |
|------|------|------|
| 빌드는 되는데 테스트 실패 | 테스트 환경 차이 | vitest.config.ts 환경 설정 |
| 로컬 통과, CI 실패 | 환경 의존성 | 환경변수, OS 차이 확인 |
| 테스트 간헐적 실패 | 비동기 타이밍 | waitFor, 충분한 타임아웃 |
| 린트 자동수정 후 빌드 실패 | 자동수정이 코드 변경 | 자동수정 후 빌드 재확인 |
| Architect 반복 거절 | 근본적 설계 문제 | 설계 단계로 돌아가기 |
| 커버리지 부족 | 엣지 케이스 미테스트 | 경계값, 에러 케이스 추가 |
