# Loop Patterns

Ralph의 자기참조 루프 패턴, 반복 전략, 진행률 추적, 루프 탈출 조건.

---

## 핵심 루프 아키텍처

### Ralph 루프 생명주기

```
┌─────────────────────────────────────────────┐
│                 RALPH LOOP                   │
│                                              │
│  START → Analyze → Plan → Execute → Verify  │
│                                    │         │
│                              Pass? ─┤        │
│                              │      │        │
│                             YES    NO        │
│                              │      │        │
│                           COMPLETE  │        │
│                              │   Diagnose    │
│                              │      │        │
│                              │   Retry? ─┐   │
│                              │   │       │   │
│                              │  YES  MAX_RETRY│
│                              │   │       │   │
│                              │   └───┐  ESCALATE│
│                              │       │       │
│                              └───────┘       │
└─────────────────────────────────────────────┘
```

### 루프 상태 모델

```typescript
interface LoopState {
  phase: 'analyze' | 'plan' | 'execute' | 'verify' | 'diagnose';
  cycle: number;
  maxCycles: number;
  startTime: number;
  tasks: Task[];
  completedTasks: Task[];
  failedAttempts: Map<string, number>;
  evidence: Evidence[];
}

interface Task {
  id: string;
  description: string;
  status: 'pending' | 'in_progress' | 'completed' | 'failed';
  dependencies: string[];
  retryCount: number;
  maxRetries: number;
}

interface Evidence {
  type: 'build' | 'test' | 'lint' | 'manual';
  result: 'pass' | 'fail';
  details: string;
  timestamp: number;
}
```

---

## Pattern 1: 단일 목표 루프

하나의 명확한 목표를 달성할 때까지 반복.

### 프로세스

```
Cycle 1:
  1. Analyze: 현재 상태 파악
  2. Plan: 수정 계획 수립
  3. Execute: 코드 수정
  4. Verify: 빌드 + 테스트
  → 실패 시 진단 후 Cycle 2

Cycle 2:
  1. Diagnose: 실패 원인 분석
  2. Plan: 수정된 계획
  3. Execute: 재수정
  4. Verify: 빌드 + 테스트
  → 성공 시 COMPLETE

종료 조건:
  - 모든 테스트 통과 (성공)
  - 3회 연속 동일 에러 (에스컬레이션)
  - 최대 사이클 도달 (타임아웃)
```

### 검증 명령어

```bash
# 빌드 검증
npm run build 2>&1

# 타입 검증
npx tsc --noEmit 2>&1

# 테스트 검증
npm test -- --run 2>&1

# 린트 검증
npx eslint src/ --quiet 2>&1

# 종합 검증 (모두 통과해야 성공)
npm run build && npx tsc --noEmit && npm test -- --run && echo "ALL PASS"
```

### 진행률 추적

```
표시 형식:
  [Cycle N/MAX] Phase: {phase} | Tasks: {completed}/{total} | Time: {elapsed}

예시:
  [Cycle 1/5] Phase: execute | Tasks: 2/5 | Time: 3m 12s
  [Cycle 2/5] Phase: verify  | Tasks: 4/5 | Time: 7m 45s
  [Cycle 2/5] Phase: complete | Tasks: 5/5 | Time: 8m 30s ✓
```

---

## Pattern 2: 다중 작업 루프

여러 독립 작업을 순차/병렬로 처리.

### 작업 의존성 그래프

```
Task A (DB 스키마) ──┐
                     ├── Task C (API 구현) ──┐
Task B (타입 정의) ──┘                       ├── Task E (통합 테스트)
                     ┌── Task D (UI 구현) ──┘
Task A ──────────────┘

실행 순서:
  Phase 1: Task A, Task B (병렬)
  Phase 2: Task C, Task D (병렬, A/B 완료 후)
  Phase 3: Task E (C/D 완료 후)
```

### 부분 실패 처리

```
시나리오: Task C 실패, Task D 성공

전략 1: 실패 작업만 재시도
  Cycle 2: Task C 재시도 (진단 후)
  → Task C 성공 시 Task E 진행

전략 2: 의존 작업 스킵
  Task E: Task C 의존 부분 스킵, Task D 의존 부분만 테스트
  → Task C 수정 후 전체 재검증

전략 3: 대안 접근
  Task C 3회 실패 → 다른 구현 방식 시도
  예: REST API → Server Action 변경
```

### 병렬 실행 규칙

```
병렬 가능 조건:
  1. 작업 간 파일 수정 범위가 겹치지 않음
  2. 작업 간 의존성 없음
  3. 각 작업의 테스트가 독립적

병렬 금지 조건:
  1. 같은 파일을 수정하는 작업
  2. DB 스키마 변경 + 해당 테이블 사용 작업
  3. 공유 상태를 변경하는 작업
```

---

## Pattern 3: 수렴 루프

목표 품질 기준에 수렴할 때까지 반복 개선.

### 수렴 지표

```
품질 점수 추적:
  Cycle 1: Build(FAIL), Test(N/A), Lint(32 errors) → Score: 0/100
  Cycle 2: Build(PASS), Test(5/10), Lint(12 errors) → Score: 45/100
  Cycle 3: Build(PASS), Test(8/10), Lint(3 errors)  → Score: 72/100
  Cycle 4: Build(PASS), Test(10/10), Lint(0 errors) → Score: 100/100 ✓

수렴 속도 판단:
  Score(N) - Score(N-1) < 5 → 정체 → 접근 방식 변경 고려
  Score(N) < Score(N-1) → 악화 → 이전 상태로 롤백
  Score(N) >= 목표 → 완료
```

### 점진적 완화 전략

```
엄격한 기준으로 시작, 교착 시 완화:

Level 1 (엄격):
  - 0 TypeScript errors
  - 0 ESLint errors
  - 100% test pass
  - Build success

Level 2 (표준) - 3회 실패 후:
  - 0 TypeScript errors
  - < 3 ESLint warnings (error 0)
  - 100% test pass
  - Build success

Level 3 (최소) - 5회 실패 후:
  - Build success
  - 핵심 테스트 통과
  - 사용자 확인 요청

Level 4 (에스컬레이션) - 7회 실패 후:
  - 현재 상태 보고
  - 사용자에게 방향 결정 요청
```

---

## Pattern 4: Architect 검증 루프

구현 완료 후 Architect 에이전트가 품질 검증.

### 검증 프로세스

```
구현자 (Sonnet) → 완료 선언
  ↓
Architect (Opus) → 코드 리뷰
  ↓
판정:
  APPROVED → 최종 완료
  REJECTED → 수정 지시 → 구현자 재작업
  CONDITIONAL → 조건 충족 후 승인

Architect 검증 항목:
  1. 원래 요구사항 충족 여부
  2. 코드 품질 (패턴 일관성, 가독성)
  3. 보안 취약점
  4. 성능 문제
  5. 엣지 케이스 처리
  6. 테스트 커버리지
```

### 피드백 루프

```
Round 1:
  Architect: "REJECTED - 이유:
    1. XSS 취약점: 사용자 입력 미이스케이프
    2. 에러 핸들링 누락: API 실패 시 무한 로딩
    3. 테스트 부족: 에러 케이스 미테스트"

Round 2 (수정 후):
  Architect: "CONDITIONAL - 보안 수정 확인.
    추가 요청: 로딩 상태 테스트 1개 추가"

Round 3 (추가 수정 후):
  Architect: "APPROVED - 모든 요건 충족"
```

---

## 루프 탈출 조건

### 성공 탈출

```
조건 (모두 충족):
  □ 빌드 성공 (npm run build)
  □ 타입 에러 0개 (tsc --noEmit)
  □ 테스트 전체 통과 (npm test)
  □ ESLint 에러 0개
  □ Architect 승인 (APPROVED)
  □ 원래 요구사항 100% 충족
```

### 실패 탈출

```
조건 (하나라도 해당):
  1. 최대 사이클 도달 (기본 5회)
  2. 동일 에러 3회 반복 (진전 없음)
  3. 품질 점수 악화 2회 연속
  4. 시간 제한 초과
  5. 해결 불가능한 외부 의존성 문제

탈출 시 행동:
  - 현재까지의 진행 상황 보고
  - 해결된 항목과 미해결 항목 분리
  - 미해결 원인 분석
  - 권장 다음 단계 제시
  - 사용자에게 판단 요청
```

### 교착 탐지

```
교착 징후:
  1. 수정 A가 에러 B를 유발
  2. 에러 B 수정이 에러 A를 유발
  → 순환 의존성

탐지 방법:
  if (cycle > 2) {
    const currentErrors = getErrors();
    const previousErrors = getPreviousErrors();

    // 같은 에러가 반복되면 교착
    const recurring = currentErrors.filter(e =>
      previousErrors.some(p => p.code === e.code && p.file === e.file)
    );

    if (recurring.length > 0) {
      escalateToArchitect(recurring);
    }
  }

해소 전략:
  1. 롤백: 교착 시작 지점으로 되돌리기
  2. 재설계: 다른 접근 방식으로 변경
  3. 분할: 문제를 더 작은 단위로 분리
  4. 에스컬레이션: 사용자/Architect에 도움 요청
```

---

## 진행 보고 형식

### 사이클별 보고

```markdown
## Cycle {N}/{MAX} Report

### 상태: {IN_PROGRESS | COMPLETED | FAILED | ESCALATED}

### 실행 내역
| # | 작업 | 결과 | 소요시간 |
|---|------|------|:--------:|
| 1 | DB 스키마 수정 | PASS | 1m 20s |
| 2 | API 엔드포인트 구현 | PASS | 2m 45s |
| 3 | UI 컴포넌트 생성 | PASS | 3m 10s |
| 4 | 단위 테스트 작성 | FAIL | 2m 00s |

### 검증 결과
- Build: PASS
- TypeScript: 0 errors
- Tests: 8/10 passing (2 failed)
- ESLint: 0 errors, 2 warnings

### 실패 분석
- test: "should handle empty state" - 빈 배열 렌더링 미처리
- test: "should validate input" - Zod 스키마 미적용

### 다음 사이클 계획
1. 빈 상태 컴포넌트 추가
2. 입력 검증 로직 추가
3. 실패한 테스트 재실행
```

### 최종 보고

```markdown
## Ralph Completion Report

### 요약
- 총 사이클: 3/5
- 총 소요시간: 12m 30s
- 최종 상태: COMPLETED

### 작업 완료 현황
| 작업 | 상태 | 사이클 |
|------|:----:|:------:|
| DB 스키마 | DONE | 1 |
| API 구현 | DONE | 1 |
| UI 구현 | DONE | 1 |
| 테스트 | DONE | 2 |
| Architect 승인 | DONE | 3 |

### 검증 증거
- Build: PASS (exit code 0)
- TypeScript: 0 errors
- Tests: 12/12 passing
- ESLint: 0 errors, 0 warnings
- Architect: APPROVED

### 변경 파일
- app/api/projects/route.ts (수정)
- components/project-list.tsx (신규)
- lib/schemas/project.ts (신규)
- tests/project.test.ts (신규)
```

---

## 안티패턴

| 안티패턴 | 설명 | 해결 |
|----------|------|------|
| 무한 루프 | 탈출 조건 없이 반복 | maxCycles + 교착 탐지 |
| 과잉 수정 | 에러 1개에 10개 파일 수정 | 최소 변경 원칙 |
| 롤백 미지원 | 악화 시 복구 불가 | 사이클마다 상태 저장 |
| 맹목적 재시도 | 같은 방법 반복 | 진단 후 전략 변경 |
| 검증 스킵 | 빠른 진행을 위해 테스트 생략 | 매 사이클 필수 검증 |
| 단일 전략 고집 | 실패해도 방법 변경 안함 | 3회 실패 시 대안 탐색 |
| 진행 보고 없음 | 사용자가 상태 파악 불가 | 사이클마다 보고 |
| 범위 확장 | 원래 요청 이상 수정 | 요구사항 엄격 준수 |

---

## 설정 가이드

### 루프 파라미터

```
기본 설정:
  maxCycles: 5          # 최대 반복 횟수
  maxRetryPerTask: 3    # 작업당 최대 재시도
  verificationLevel: 1  # 1(엄격) ~ 4(최소)
  architectReview: true  # Architect 검증 활성화
  timeoutMinutes: 30    # 최대 실행 시간

빠른 수정 모드:
  maxCycles: 3
  maxRetryPerTask: 2
  verificationLevel: 2
  architectReview: false
  timeoutMinutes: 10

철저한 모드:
  maxCycles: 7
  maxRetryPerTask: 3
  verificationLevel: 1
  architectReview: true
  timeoutMinutes: 60
```
