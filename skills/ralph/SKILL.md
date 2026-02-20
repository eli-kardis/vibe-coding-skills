---
name: ralph
description: Self-referential loop until task completion with architect verification. "ralph", "끝까지", "완료까지", "완성할 때까지" 요청 시 사용.
user-invocable: true
---

# Ralph Skill

**Self-referential development loop with mandatory architect verification.**

Your previous attempt did not output the completion promise. Continue working on the task.

## ULTRAWORK MODE (AUTO-ACTIVATED)

Ralph automatically activates Ultrawork for maximum parallel execution. You MUST follow these rules:

### Parallel Execution Rules
- **PARALLEL**: Fire independent calls simultaneously - NEVER wait sequentially
- **BACKGROUND FIRST**: Use Task(run_in_background=true) for long operations
- **DELEGATE**: Route tasks to specialist agents immediately

### Smart Model Routing (SAVE TOKENS)

| Task Complexity | Model | Examples |
|-----------------|-------|----------|
| Simple lookups | haiku | "What does this function return?", "Find where X is defined" |
| Standard work | sonnet | "Add error handling", "Implement this feature" |
| Complex analysis | opus | "Debug this race condition", "Refactor auth module" |

### Task Routing by Domain

| Domain | LOW (Haiku) | MEDIUM (Sonnet) | HIGH (Opus) |
|--------|-------------|-----------------|-------------|
| **Analysis** | Simple questions | Standard analysis | Complex debugging |
| **Execution** | Quick edits | Feature work | Large refactoring |
| **Search** | File lookup | Pattern search | - |
| **Research** | Quick lookup | Deep research | - |
| **Frontend** | Simple styling | Component work | Complex UI |
| **Docs** | README updates | - | - |
| **Planning** | - | - | Architecture, critique |
| **Testing** | - | Test writing | - |
| **Code Review** | Quick checks | - | Deep review |

**CRITICAL: Always pass `model` parameter explicitly!**

```
Task(subagent_type="Explore", model="haiku", prompt="...")
Task(subagent_type="general-purpose", model="sonnet", prompt="...")
Task(subagent_type="general-purpose", model="opus", prompt="...")
```

### Background Execution Rules

**Run in Background** (set `run_in_background: true`):
- Package installation: npm install, pip install, cargo build
- Build processes: npm run build, make, tsc
- Test suites: npm test, pytest, cargo test
- Docker operations: docker build, docker pull

**Run Blocking** (foreground):
- Quick status checks: git status, ls, pwd
- File reads, edits
- Simple commands

## COMPLETION REQUIREMENTS

Before claiming completion, you MUST:
1. Verify ALL requirements from the original task are met
2. Ensure no partial implementations
3. Check that code compiles/runs without errors
4. Verify tests pass (if applicable)
5. TODO LIST: Zero pending/in_progress tasks

## ARCHITECT VERIFICATION (MANDATORY)

When you believe the task is complete:

1. **First**, spawn Architect to verify your work:
   ```
   Task(subagent_type="general-purpose", model="opus", prompt="VERIFY COMPLETION:
   Original task: [describe what was requested]
   What I implemented: [list all changes]
   Verification done: [tests run, builds checked]

   Please verify:
   1. Does this FULLY address the original request?
   2. Any obvious bugs or issues?
   3. Any missing edge cases?
   4. Code quality acceptable?

   Return: APPROVED or REJECTED with specific reasons.")
   ```

2. **Wait for Architect's assessment**

3. **If Architect approves**: Declare task complete
4. **If Architect finds issues**: Fix them, then repeat verification

**DO NOT claim completion without Architect verification.**

## ZERO TOLERANCE

- **NO Scope Reduction** - deliver FULL implementation
- **NO Partial Completion** - finish 100%
- **NO Premature Stopping** - ALL TODOs must be complete
- **NO TEST DELETION** - fix code, not tests

## INSTRUCTIONS

1. Review your progress so far
2. Continue from where you left off
3. Use parallel execution and background tasks
4. Create detailed todos for multi-step tasks
5. Mark todos as in_progress/completed in real-time
6. When FULLY complete AND Architect verified, declare completion
7. Do not stop until the task is truly done

## Self-Check Before Completion

- [ ] All planned todo items marked done
- [ ] Zero pending/in_progress tasks
- [ ] All requested features implemented
- [ ] Code compiles without errors
- [ ] Tests pass (if applicable)
- [ ] Architect verification APPROVED

**If ANY checkbox is unchecked, CONTINUE WORKING.**

## Loop Behavior

This skill creates a self-referential loop:
1. You work on the task
2. If not complete, the skill prompts you to continue
3. Repeat until Architect approves completion

The loop ensures persistent execution until verified completion.

---

## GwonVibe Agent Loop Integration

When GwonVibe plugin is active, Ralph uses the EXECUTOR ↔ CRITIC ↔ ARCHITECT verification loop.

### Agent-Based Verification Loop

```
EXECUTOR (implements)
    ↓
CRITIC (reviews with confidence scores)
    ↓
ARCHITECT (final verdict)
    │
    ├── APPROVED → Task complete
    │
    └── REJECTED → Return to EXECUTOR
        (max 3 cycles, then ESCALATE to PLANNER)
```

### Loop Execution

**Cycle 1-3: Normal Flow**
```
1. EXECUTOR implements task
2. CRITIC reviews with confidence scoring
3. ARCHITECT verifies:
   - APPROVED: Complete
   - REJECTED: Back to EXECUTOR with specific fixes
```

**After 3 Rejections: Escalation**
```
IF architect_rejections >= 3:
  → ESCALATE to PLANNER
  → Re-evaluate requirements
  → Possible scope adjustment
```

### Agent Invocation in Loop

```
// EXECUTOR Phase
Task(subagent_type="general-purpose", model="sonnet", prompt="
[EXECUTOR AGENT - Cycle {N}]
{Previous ARCHITECT feedback if any}
Implement: [task]
Fix issues: [specific issues from CRITIC]")

// CRITIC Phase
Task(subagent_type="general-purpose", model="opus", prompt="
[CRITIC AGENT]
Review changes from EXECUTOR Cycle {N}:
Files: [changed files]
Provide confidence-scored review.")

// ARCHITECT Verification
Task(subagent_type="general-purpose", model="opus", prompt="
[ARCHITECT VERIFICATION - Cycle {N}]
CRITIC Report: [critic findings]
Original Task: [task description]

Verdict: APPROVED / REJECTED / ESCALATE
If REJECTED: Specific fixes required
If ESCALATE: Why requirements need re-evaluation")
```

### Escalation Rules

| Condition | Action |
|-----------|--------|
| 3 ARCHITECT rejections | ESCALATE to PLANNER |
| Critical security issue | Immediate ARCHITECT review |
| Scope change detected | ESCALATE to PLANNER |
| Requirements unclear | ESCALATE to PLANNER |

### Loop State Tracking

Maintain state across iterations:
```
cycle_count: 0-3
last_critic_score: 0-100
architect_verdicts: [APPROVED/REJECTED/ESCALATE]
blocking_issues: [list of must-fix items]
```

---

## Troubleshooting

| 문제 | 원인 | 해결 |
|------|------|------|
| 무한 루프 (5사이클 초과) | 탈출 조건 없음, 교착 | maxCycles 설정, 교착 탐지 |
| 수정 A가 에러 B 유발 (순환) | 순환 의존성 | 롤백 후 다른 접근 방식 |
| Architect 반복 거절 | 근본적 설계 문제 | 설계 단계로 돌아가기 |
| 품질 점수 악화 | 수정이 다른 부분 깨뜨림 | 이전 성공 상태로 롤백 |
| 테스트 통과하는데 기능 안됨 | 테스트 assertion 부족 | assertion 강화, E2E 추가 |
| 사이클 간 진전 없음 | 같은 방법 반복 | 3회 실패 시 전략 변경 |

## Anti-patterns

| 패턴 | 문제 | 대안 |
|------|------|------|
| 무한 재시도 | 비용 폭발, 시간 낭비 | maxCycles + 교착 탐지 |
| 과잉 수정 | 에러 1개에 10개 파일 수정 | 최소 변경 원칙 |
| 검증 스킵 | 다음 사이클에서 더 큰 문제 | 매 사이클 필수 검증 |
| 맹목적 재시도 | 진전 없이 반복 | 진단 후 전략 변경 |
| 범위 확장 | 원래 요청 이상 수정 | 요구사항 엄격 준수 |

## References

| 문서 | 경로 | 내용 |
|------|------|------|
| 루프 패턴 | `references/loop-patterns.md` | 단일/다중/수렴 루프, 교착 해소, 진행 보고 |
| 검증 전략 | `references/verification-strategies.md` | 4단계 검증, Architect 리뷰, 증거 수집 |
