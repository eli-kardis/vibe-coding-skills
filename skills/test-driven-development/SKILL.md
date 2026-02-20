---
name: test-driven-development
description: Use when implementing any feature or bugfix, before writing implementation code - write the test first, watch it fail, write minimal code to pass; ensures tests actually verify behavior by requiring failure first. "tdd", "테스트 주도", "Red-Green-Refactor" 요청 시 사용.
user-invocable: true
---

# Test-Driven Development (TDD)

## Overview

Write the test first. Watch it fail. Write minimal code to pass.

**Core principle:** If you didn't watch the test fail, you don't know if it tests the right thing.

**Violating the letter of the rules is violating the spirit of the rules.**

## When to Use

**Always:**
- New features
- Bug fixes
- Refactoring
- Behavior changes

**Exceptions (ask your human partner):**
- Throwaway prototypes
- Generated code
- Configuration files

Thinking "skip TDD just this once"? Stop. That's rationalization.

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Write code before the test? Delete it. Start over.

**No exceptions:**
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete

Implement fresh from tests. Period.

## Red-Green-Refactor

```dot
digraph tdd_cycle {
    rankdir=LR;
    red [label="RED\nWrite failing test", shape=box, style=filled, fillcolor="#ffcccc"];
    verify_red [label="Verify fails\ncorrectly", shape=diamond];
    green [label="GREEN\nMinimal code", shape=box, style=filled, fillcolor="#ccffcc"];
    verify_green [label="Verify passes\nAll green", shape=diamond];
    refactor [label="REFACTOR\nClean up", shape=box, style=filled, fillcolor="#ccccff"];
    next [label="Next", shape=ellipse];

    red -> verify_red;
    verify_red -> green [label="yes"];
    verify_red -> red [label="wrong\nfailure"];
    green -> verify_green;
    verify_green -> refactor [label="yes"];
    verify_green -> green [label="no"];
    refactor -> verify_green [label="stay\ngreen"];
    verify_green -> next;
    next -> red;
}
```

### RED - Write Failing Test

Write one minimal test showing what should happen.

<Good>
```typescript
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };

  const result = await retryOperation(operation);

  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```
Clear name, tests real behavior, one thing
</Good>

<Bad>
```typescript
test('retry works', async () => {
  const mock = jest.fn()
    .mockRejectedValueOnce(new Error())
    .mockRejectedValueOnce(new Error())
    .mockResolvedValueOnce('success');
  await retryOperation(mock);
  expect(mock).toHaveBeenCalledTimes(3);
});
```
Vague name, tests mock not code
</Bad>

**Requirements:**
- One behavior
- Clear name
- Real code (no mocks unless unavoidable)

### Verify RED - Watch It Fail

**MANDATORY. Never skip.**

```bash
npm test path/to/test.test.ts
```

Confirm:
- Test fails (not errors)
- Failure message is expected
- Fails because feature missing (not typos)

**Test passes?** You're testing existing behavior. Fix test.

**Test errors?** Fix error, re-run until it fails correctly.

### GREEN - Minimal Code

Write simplest code to pass the test.

<Good>
```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === 2) throw e;
    }
  }
  throw new Error('unreachable');
}
```
Just enough to pass
</Good>

<Bad>
```typescript
async function retryOperation<T>(
  fn: () => Promise<T>,
  options?: {
    maxRetries?: number;
    backoff?: 'linear' | 'exponential';
    onRetry?: (attempt: number) => void;
  }
): Promise<T> {
  // YAGNI
}
```
Over-engineered
</Bad>

Don't add features, refactor other code, or "improve" beyond the test.

### Verify GREEN - Watch It Pass

**MANDATORY.**

```bash
npm test path/to/test.test.ts
```

Confirm:
- Test passes
- Other tests still pass
- Output pristine (no errors, warnings)

**Test fails?** Fix code, not test.

**Other tests fail?** Fix now.

### REFACTOR - Clean Up

After green only:
- Remove duplication
- Improve names
- Extract helpers

Keep tests green. Don't add behavior.

### Repeat

Next failing test for next feature.

## Good Tests

| Quality | Good | Bad |
|---------|------|-----|
| **Minimal** | One thing. "and" in name? Split it. | `test('validates email and domain and whitespace')` |
| **Clear** | Name describes behavior | `test('test1')` |
| **Shows intent** | Demonstrates desired API | Obscures what code should do |

## Why Order Matters

**"I'll write tests after to verify it works"**

Tests written after code pass immediately. Passing immediately proves nothing:
- Might test wrong thing
- Might test implementation, not behavior
- Might miss edge cases you forgot
- You never saw it catch the bug

Test-first forces you to see the test fail, proving it actually tests something.

**"I already manually tested all the edge cases"**

Manual testing is ad-hoc. You think you tested everything but:
- No record of what you tested
- Can't re-run when code changes
- Easy to forget cases under pressure
- "It worked when I tried it" ≠ comprehensive

Automated tests are systematic. They run the same way every time.

**"Deleting X hours of work is wasteful"**

Sunk cost fallacy. The time is already gone. Your choice now:
- Delete and rewrite with TDD (X more hours, high confidence)
- Keep it and add tests after (30 min, low confidence, likely bugs)

The "waste" is keeping code you can't trust. Working code without real tests is technical debt.

**"TDD is dogmatic, being pragmatic means adapting"**

TDD IS pragmatic:
- Finds bugs before commit (faster than debugging after)
- Prevents regressions (tests catch breaks immediately)
- Documents behavior (tests show how to use code)
- Enables refactoring (change freely, tests catch breaks)

"Pragmatic" shortcuts = debugging in production = slower.

**"Tests after achieve the same goals - it's spirit not ritual"**

No. Tests-after answer "What does this do?" Tests-first answer "What should this do?"

Tests-after are biased by your implementation. You test what you built, not what's required. You verify remembered edge cases, not discovered ones.

Tests-first force edge case discovery before implementing. Tests-after verify you remembered everything (you didn't).

30 minutes of tests after ≠ TDD. You get coverage, lose proof tests work.

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests passing immediately prove nothing. |
| "Tests after achieve same goals" | Tests-after = "what does this do?" Tests-first = "what should this do?" |
| "Already manually tested" | Ad-hoc ≠ systematic. No record, can't re-run. |
| "Deleting X hours is wasteful" | Sunk cost fallacy. Keeping unverified code is technical debt. |
| "Keep as reference, write tests first" | You'll adapt it. That's testing after. Delete means delete. |
| "Need to explore first" | Fine. Throw away exploration, start with TDD. |
| "Test hard = design unclear" | Listen to test. Hard to test = hard to use. |
| "TDD will slow me down" | TDD faster than debugging. Pragmatic = test-first. |
| "Manual test faster" | Manual doesn't prove edge cases. You'll re-test every change. |
| "Existing code has no tests" | You're improving it. Add tests for existing code. |

## Red Flags - STOP and Start Over

- Code before test
- Test after implementation
- Test passes immediately
- Can't explain why test failed
- Tests added "later"
- Rationalizing "just this once"
- "I already manually tested it"
- "Tests after achieve the same purpose"
- "It's about spirit not ritual"
- "Keep as reference" or "adapt existing code"
- "Already spent X hours, deleting is wasteful"
- "TDD is dogmatic, I'm being pragmatic"
- "This is different because..."

**All of these mean: Delete code. Start over with TDD.**

## Example: Bug Fix

**Bug:** Empty email accepted

**RED**
```typescript
test('rejects empty email', async () => {
  const result = await submitForm({ email: '' });
  expect(result.error).toBe('Email required');
});
```

**Verify RED**
```bash
$ npm test
FAIL: expected 'Email required', got undefined
```

**GREEN**
```typescript
function submitForm(data: FormData) {
  if (!data.email?.trim()) {
    return { error: 'Email required' };
  }
  // ...
}
```

**Verify GREEN**
```bash
$ npm test
PASS
```

**REFACTOR**
Extract validation for multiple fields if needed.

## Verification Checklist

Before marking work complete:

- [ ] Every new function/method has a test
- [ ] Watched each test fail before implementing
- [ ] Each test failed for expected reason (feature missing, not typo)
- [ ] Wrote minimal code to pass each test
- [ ] All tests pass
- [ ] Output pristine (no errors, warnings)
- [ ] Tests use real code (mocks only if unavoidable)
- [ ] Edge cases and errors covered

Can't check all boxes? You skipped TDD. Start over.

## When Stuck

| Problem | Solution |
|---------|----------|
| Don't know how to test | Write wished-for API. Write assertion first. Ask your human partner. |
| Test too complicated | Design too complicated. Simplify interface. |
| Must mock everything | Code too coupled. Use dependency injection. |
| Test setup huge | Extract helpers. Still complex? Simplify design. |

## Debugging Integration

Bug found? Write failing test reproducing it. Follow TDD cycle. Test proves fix and prevents regression.

Never fix bugs without a test.

## Final Rule

```
Production code → test exists and failed first
Otherwise → not TDD
```

No exceptions without your human partner's permission.

---

## [UltraQA Mode] ⚡ NEW - Autonomous QA Cycling

`/tdd --auto` 또는 "자동 QA" 요청 시 활성화되는 자율 QA 사이클링 모드.

### Goal Types

| 옵션 | 목표 | 검증 대상 |
|------|------|----------|
| `--tests` | 테스트 | 모든 테스트 스위트 통과 |
| `--build` | 빌드 | 빌드 성공 (exit 0) |
| `--lint` | 린트 | 린트 에러 없음 |
| `--typecheck` | 타입체크 | TypeScript 에러 없음 |
| `--all` | 전체 | 위 4개 모두 통과 |

### Cycle Workflow (최대 5회)

```
[Cycle N/5] QA 실행 → 결과 확인 → 실패 시 진단 → 수정 → 반복
```

**각 사이클:**
1. **QA 실행**: 목표 타입에 따른 검증 실행
2. **결과 확인**: 통과 → 성공 종료, 실패 → 다음 단계
3. **Architect 진단**: 실패 원인 분석 (opus 모델 사용)
   ```
   Task(subagent_type="general-purpose", model="opus", prompt="DIAGNOSE FAILURE:
   Goal: [goal type]
   Output: [test/build output]
   Provide root cause and specific fix recommendations.")
   ```
4. **수정 적용**: 진단 결과에 따라 코드 수정
5. **반복**: 1단계로 돌아감

### Exit Conditions

| 조건 | 액션 |
|------|------|
| **목표 달성** | 성공 종료: "QA COMPLETE: Goal met after N cycles" |
| **5회 도달** | 진단과 함께 종료: "QA STOPPED: Max cycles. Diagnosis: ..." |
| **동일 실패 3회** | 조기 종료: "QA STOPPED: Same failure 3x. Root cause: ..." |
| **환경 에러** | 에러 종료: "QA ERROR: [dependency/config issue]" |

### Progress Output

매 사이클마다 진행 상황 출력:
```
[QA Cycle 1/5] Running tests...
[QA Cycle 1/5] FAILED - 3 tests failing
[QA Cycle 1/5] Architect diagnosing...
[QA Cycle 1/5] Fixing: auth.test.ts - missing mock
[QA Cycle 2/5] Running tests...
[QA Cycle 2/5] PASSED - All 47 tests pass
[QA COMPLETE] Goal met after 2 cycles
```

### Failure Pattern Tracking

동일 실패 감지를 위해 각 실패 기록:
- 실패 메시지 해시 비교
- 3회 연속 동일 실패 시 조기 종료
- 근본 원인 분석 후 사용자에게 보고

### Important Rules

1. **가능하면 병렬 실행** - 진단과 수정 준비 동시 진행
2. **실패 추적** - 패턴 감지를 위해 각 실패 기록
3. **패턴 감지 시 조기 종료** - 3회 동일 실패 = 중단 및 보고
4. **명확한 출력** - 사용자가 항상 현재 사이클과 상태를 알 수 있게
5. **TDD 원칙 유지** - 새 코드 작성 시 여전히 테스트 먼저

---

## Troubleshooting

| 문제 | 원인 | 해결 |
|------|------|------|
| 테스트가 항상 통과 | assertion 없거나 너무 느슨 | Red 단계에서 반드시 실패 확인 |
| 테스트 간헐적 실패 (flaky) | 비동기 타이밍, 공유 상태 | waitFor 사용, 테스트 격리 |
| 모킹 후 원본 동작 깨짐 | mock restore 누락 | afterEach에서 vi.restoreAllMocks() |
| 테스트 실행 느림 (30초+) | 불필요한 E2E, 무거운 setup | 단위 테스트 비율 높이기, 병렬 실행 |
| 커버리지 높은데 버그 발견 | 경계값/에러 케이스 미테스트 | mutation testing으로 검증 |
| Server Component 테스트 불가 | 비동기 컴포넌트 렌더링 | next/jest async component 지원 확인 |

## Anti-patterns

| 패턴 | 문제 | 대안 |
|------|------|------|
| 구현 후 테스트 작성 | 테스트가 구현에 맞춰져 실제 검증 안됨 | 반드시 Red 먼저 (실패 확인) |
| 테스트에서 구현 세부사항 검증 | 리팩토링 시 테스트 깨짐 | 행위(behavior) 기반 테스트 |
| 테스트 삭제로 통과시키기 | 회귀 버그 방지 기능 상실 | 코드를 수정, 테스트는 유지 |
| 하나의 테스트에 다수 assertion | 실패 원인 파악 어려움 | 테스트당 하나의 개념 검증 |
| 모든 것을 모킹 | 통합 시 실제 동작과 괴리 | 외부 의존성만 모킹, 내부는 실제 사용 |

## References

| 문서 | 경로 | 내용 |
|------|------|------|
| TDD 패턴 | `references/tdd-patterns.md` | Triangulation, TPP, Test Doubles, 안티패턴 |
| 테스트 전략 | `references/testing-strategies.md` | 피라미드, Vitest/Playwright, CI/CD, 커버리지 |
