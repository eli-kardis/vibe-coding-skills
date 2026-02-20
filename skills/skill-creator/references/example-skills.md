# Example Skills

3가지 규모의 완전한 예제 스킬. 설계 결정 이유 포함.

---

## 예제 1: 소형 스킬 - 코드 리뷰 가드

단일 SKILL.md만으로 구성된 Guard형 스킬.

### 구조

```
code-review-guard/
└── SKILL.md  (~40줄)
```

### SKILL.md

```markdown
---
name: code-review-guard
description: This skill should be used when reviewing code changes before commit
  or PR creation. Use when the user requests "코드 리뷰", "PR 준비", "코드 검사",
  or when code modifications are complete and need verification.
---

# Code Review Guard

코드 변경 후 커밋/PR 전 필수 검증 스킬.

## Checklist

변경된 모든 파일에 대해 확인:

### 필수 (차단)
- [ ] console.log/debugger 제거
- [ ] TODO/FIXME 주석 처리 여부 확인
- [ ] 하드코딩된 시크릿/URL 없음
- [ ] 타입 에러 없음 (any 남발 금지)
- [ ] 사용하지 않는 import 제거

### 권장 (경고)
- [ ] 함수 길이 50줄 이내
- [ ] 파일 길이 300줄 이내
- [ ] 매직 넘버 상수화
- [ ] 에러 핸들링 존재

## Workflow

1. `git diff --cached` 또는 `git diff` 로 변경 파일 확인
2. 각 파일에 Checklist 적용
3. 위반 사항을 `file:line` 형식으로 보고

## Report Format

| 파일 | 라인 | 심각도 | 내용 |
|------|------|--------|------|
| src/api.ts | 23 | ERROR | console.log 남아있음 |
| src/utils.ts | 145 | WARN | 함수 길이 67줄 |
```

### 설계 결정

- **references/ 없음**: 규칙이 간단하고 SKILL.md 한 파일로 충분
- **Guard형**: 코드 품질을 자동 검증하는 방어적 역할
- **트리거**: 커밋/PR 전 시점에 자연스럽게 발동

---

## 예제 2: 중형 스킬 - API 문서화

SKILL.md + references/ 2파일로 구성된 Knowledge형 스킬.

### 구조

```
api-documenter/
├── SKILL.md              (~80줄)
└── references/
    ├── openapi-patterns.md   (~200줄)
    └── documentation-style.md (~150줄)
```

### SKILL.md

```markdown
---
name: api-documenter
description: This skill should be used when creating or updating API documentation.
  Use when the user requests "API 문서화", "Swagger 생성", "엔드포인트 문서",
  or when new API routes are added and need documentation.
---

# API Documenter

API 엔드포인트의 자동 문서화 스킬.

## Workflow

### Phase 1: API 탐색
프로젝트의 API 라우트를 자동으로 탐색한다.

```bash
# Next.js App Router
find app/api -name "route.ts" -o -name "route.js"

# Express/Fastify
grep -rn "app\.\(get\|post\|put\|delete\|patch\)" --include="*.ts"
```

### Phase 2: 문서 생성
각 엔드포인트에 대해 다음을 문서화한다:

| 항목 | 필수 |
|------|:----:|
| HTTP 메서드 + 경로 | O |
| 설명 (한국어) | O |
| 요청 파라미터 | O |
| 요청 바디 스키마 | 조건부 |
| 응답 스키마 | O |
| 에러 응답 | O |
| 인증 필요 여부 | O |

### Phase 3: 검증
- 모든 라우트가 문서화되었는지 확인
- 스키마와 실제 타입이 일치하는지 확인
- 예시 요청/응답이 유효한 JSON인지 확인

## Anti-patterns
| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| 코드와 문서 불일치 | 혼란 | 코드에서 자동 추출 |
| 에러 응답 미문서화 | API 사용 어려움 | 모든 에러 코드 포함 |
| 예시 없음 | 사용법 불명확 | curl/fetch 예시 필수 |

## References
- `references/openapi-patterns.md` - OpenAPI 3.0 스펙 패턴
- `references/documentation-style.md` - 문서 스타일 가이드
```

### references/openapi-patterns.md (발췌)

```markdown
# OpenAPI Patterns

## 기본 엔드포인트 정의

### GET 엔드포인트
{code block with OpenAPI YAML for GET endpoint}

### POST 엔드포인트
{code block with OpenAPI YAML for POST endpoint with request body}

## 공통 패턴
### 페이지네이션
{pagination parameter schema}

### 에러 응답
{standardized error response schema}

## Next.js App Router → OpenAPI 변환
### route.ts 파라미터 → path parameters
### searchParams → query parameters
### Request body → requestBody schema
```

### references/documentation-style.md (발췌)

```markdown
# Documentation Style Guide

## 엔드포인트 설명 규칙
- 동사로 시작: "사용자 목록을 조회합니다"
- 비즈니스 컨텍스트 포함
- 부작용 명시 (데이터 변경, 이메일 발송 등)

## 예시 작성 규칙
- curl + fetch 예시 모두 제공
- 성공 + 실패 케이스 모두 포함
- 실제 데이터와 유사한 더미 데이터 사용
```

### 설계 결정

- **Knowledge형**: API 문서화 지식 + 패턴을 제공
- **references/ 2파일**: OpenAPI 스펙은 상세해서 별도 파일, 스타일 가이드도 분리
- **Phase 기반 워크플로우**: 탐색 → 생성 → 검증 순서 보장
- **scripts/ 없음**: 프로젝트마다 구조가 달라 스크립트 범용화 어려움

---

## 예제 3: 대형 스킬 - 테스트 자동화

SKILL.md + references/ 5파일 + scripts/로 구성된 Orchestrator형 스킬.

### 구조

```
test-automation/
├── SKILL.md                     (~200줄)
├── scripts/
│   ├── coverage_report.py       # 커버리지 분석
│   └── generate_test.py         # 테스트 템플릿 생성
└── references/
    ├── unit-test-patterns.md    (~300줄) # 단위 테스트 패턴
    ├── integration-patterns.md  (~250줄) # 통합 테스트 패턴
    ├── e2e-patterns.md          (~250줄) # E2E 테스트 패턴
    ├── mocking-guide.md         (~200줄) # 모킹 가이드
    └── troubleshooting.md       (~200줄) # 문제 해결
```

### SKILL.md

```markdown
---
name: test-automation
description: This skill should be used when writing tests or improving test coverage.
  Supports unit, integration, and E2E tests with Vitest, Jest, and Playwright.
  Use when the user requests "테스트 작성", "테스트 추가", "커버리지 확인",
  "E2E 테스트", or when new code needs test coverage.
---

# Test Automation

테스트 작성 및 커버리지 관리 스킬.

## Decision Tree

```
테스트 대상 확인
├─ 순수 함수/유틸리티 → 단위 테스트 (references/unit-test-patterns.md)
├─ API 엔드포인트 → 통합 테스트 (references/integration-patterns.md)
├─ UI 컴포넌트
│   ├─ 로직 중심 → 단위 테스트 + React Testing Library
│   └─ 인터랙션 중심 → E2E (references/e2e-patterns.md)
└─ 전체 플로우 → E2E (references/e2e-patterns.md)
```

## Quick Start

### 커버리지 분석
```bash
python scripts/coverage_report.py [--path src/] [--threshold 80]
```

### 테스트 템플릿 생성
```bash
python scripts/generate_test.py src/utils/validator.ts
# → __tests__/utils/validator.test.ts 생성
```

## Workflow

### Phase 1: 분석
1. 테스트 대상 코드 읽기
2. 기존 테스트 확인
3. Decision Tree로 테스트 유형 결정

### Phase 2: 테스트 작성
1. 테스트 파일 생성 (scripts/generate_test.py 또는 수동)
2. references/에서 해당 패턴 참조
3. 기본 케이스 → 엣지 케이스 → 에러 케이스 순서

### Phase 3: 실행 및 검증
```bash
# Vitest
npx vitest run --coverage

# Jest
npx jest --coverage

# Playwright
npx playwright test
```

### Phase 4: 커버리지 리포트
```bash
python scripts/coverage_report.py --threshold 80
```

## Naming Convention

| 패턴 | 형식 |
|------|------|
| 파일명 | `[대상].test.ts` |
| describe | 함수명 또는 컴포넌트명 |
| it/test | "should [기대 동작] when [조건]" |

## Anti-patterns
| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| 구현 테스트 | 리팩터링 시 깨짐 | 동작(behavior) 테스트 |
| sleep() 사용 | Flaky | 조건부 대기 |
| 전역 상태 공유 | 테스트 간 의존 | 각 테스트 독립 |
| 과도한 E2E | 느림, 불안정 | 피라미드 유지 |
| 100% 커버리지 추구 | ROI 낮음 | 핵심 경로 80%+ |

## Troubleshooting
→ `references/troubleshooting.md` 참조

## References
- `references/unit-test-patterns.md` - 단위 테스트 패턴
- `references/integration-patterns.md` - 통합 테스트 패턴
- `references/e2e-patterns.md` - E2E 테스트 패턴
- `references/mocking-guide.md` - 모킹/스텁 가이드
- `references/troubleshooting.md` - 문제 해결
```

### 설계 결정

- **Orchestrator형**: 여러 테스트 유형을 상황에 맞게 조합
- **Decision Tree**: Claude가 올바른 테스트 유형을 자동 선택
- **scripts/ 2파일**: 반복 작업(커버리지, 템플릿)은 스크립트화
- **references/ 5파일**: 테스트 유형별 상세 패턴 분리 → 필요한 것만 로드
- **Naming Convention**: 일관된 테스트 명명으로 가독성 보장
- **테스트 피라미드 강조**: 과도한 E2E 방지

---

## 규모별 선택 가이드

| 기준 | 소형 | 중형 | 대형 |
|------|------|------|------|
| SKILL.md | <50줄 | 50~150줄 | 150~250줄 |
| references/ | 0개 | 1~3개 | 3~6개 |
| scripts/ | 0개 | 0~1개 | 1~3개 |
| 복잡도 | 단일 체크리스트 | 3단계 워크플로우 | Decision Tree + 분기 |
| 적합 상황 | 간단한 검증 | 도메인별 가이드 | 복잡한 자동화 |
| 작성 시간 | 30분 | 2~3시간 | 반나절~하루 |
