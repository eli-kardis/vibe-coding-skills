---
name: feature-dev
description: Comprehensive feature development workflow with codebase exploration, architecture design, implementation, quality review, testing, and documentation. This skill should be used when developing new features, implementing complex functionality, or making significant code changes that require systematic planning and review.
---

# Feature Development

A systematic 9-phase approach to building new features. Instead of jumping straight into code, this workflow guides through understanding the codebase, asking clarifying questions, designing architecture, implementing, testing, and ensuring quality—resulting in better-designed features that integrate seamlessly with existing code.

## Philosophy

Building features requires more than just writing code:
- **Understand the codebase** before making changes
- **Ask questions** to clarify ambiguous requirements
- **Design thoughtfully** before implementing
- **Test thoroughly** after building
- **Document properly** for future maintenance

## The 9-Phase Workflow

### Phase 1: Discovery
**Goal**: Understand what needs to be built

**Actions**:
1. Create todo list with all phases
2. If feature unclear, ask user for:
   - What problem are they solving?
   - What should the feature do?
   - Any constraints or requirements?
3. Summarize understanding and confirm with user

---

### Phase 2: Codebase Exploration
**Goal**: Understand relevant existing code and patterns

Load the `codebase-exploration` skill for detailed guidance.

**Actions**:
1. Launch 2-3 code-explorer agents in parallel, each targeting different aspects:
   - Similar features and their implementation
   - Architecture and abstractions
   - Current implementation of related areas
2. Include a list of 5-10 key files to read from each agent
3. Read all identified files to build deep understanding
4. Present comprehensive summary of findings

---

### Phase 3: Clarifying Questions
**Goal**: Fill in gaps and resolve all ambiguities

**CRITICAL**: DO NOT SKIP. This is one of the most important phases.

**Actions**:
1. Review codebase findings and feature request
2. Identify underspecified aspects:
   - Edge cases
   - Error handling
   - Integration points
   - Scope boundaries
   - Backward compatibility
   - Performance needs
3. **Present all questions in organized list**
4. **Wait for user answers before proceeding**

---

### Phase 4: Architecture Design
**Goal**: Design multiple implementation approaches with trade-offs

Load the `architecture-design` skill for detailed guidance.

**Actions**:
1. Launch 2-3 code-architect agents with different focuses:
   - Minimal changes (smallest change, maximum reuse)
   - Clean architecture (maintainability, elegant abstractions)
   - Pragmatic balance (speed + quality)
2. Form opinion on which fits best for this task
3. Present to user:
   - Brief summary of each approach
   - Trade-offs comparison
   - **Recommendation with reasoning**
4. **Ask user which approach they prefer**

---

### Phase 5: Implementation
**Goal**: Build the feature

Load the `implementation-guide` skill for detailed guidance.

**DO NOT START WITHOUT USER APPROVAL**

**Actions**:
1. Wait for explicit user approval
2. Read all relevant files identified in previous phases
3. Implement following chosen architecture
4. Follow codebase conventions strictly
5. Write clean, well-documented code
6. Update todos as progress is made

---

### Phase 6: Quality Review
**Goal**: Ensure code is simple, DRY, elegant, and functionally correct

Load the `code-quality` skill for detailed guidance.

**Actions**:
1. Launch 3 code-reviewer agents with different focuses:
   - Simplicity/DRY/elegance
   - Bugs/functional correctness
   - Project conventions/abstractions
2. Consolidate findings and identify highest severity issues
3. **Present findings and ask what user wants to do**:
   - Fix now
   - Fix later
   - Proceed as-is
4. Address issues based on user decision

---

### Phase 7: Testing & Verification
**Goal**: Ensure implementation is correct and robust

Load the `testing-strategy` skill for detailed guidance.

**Actions**:
1. Run existing tests to ensure no regressions
2. Add new tests for the implemented feature:
   - Unit tests for core logic
   - Integration tests for interactions
   - Edge case tests
3. Verify all tests pass
4. Check for type errors, lint issues
5. **Present test results to user**

---

### Phase 8: Documentation
**Goal**: Document what was built for future maintenance

**Actions**:
1. Update inline code comments where needed
2. Update or create relevant documentation:
   - API documentation
   - Usage examples
   - Architecture decisions
3. Prepare commit message summarizing changes
4. Note any follow-up tasks or technical debt

---

### Phase 9: Summary
**Goal**: Document what was accomplished

**Actions**:
1. Mark all todos complete
2. Summarize:
   - What was built
   - Key decisions made
   - Files modified/created
   - Test coverage
   - Suggested next steps

---

## Specialized Agents

### code-explorer
Deeply analyzes existing codebase features by tracing execution paths, mapping architecture layers, understanding patterns and abstractions.

**When triggered**: Automatically in Phase 2, manually when exploring code

### code-architect
Designs feature architectures by analyzing existing patterns and providing comprehensive implementation blueprints.

**When triggered**: Automatically in Phase 4, manually for architecture design

### code-reviewer
Reviews code for bugs, logic errors, security vulnerabilities, code quality issues, and adherence to project conventions.

**When triggered**: Automatically in Phase 6, manually after writing code

---

## Utility Scripts

### scripts/init_feature.py
Initialize a new feature development session with todo list template.

```bash
python scripts/init_feature.py "Feature description"
```

### scripts/validate_feature.py
Run validation checks on implemented feature.

```bash
python scripts/validate_feature.py
```

### scripts/generate_summary.py
Generate summary of changes for commit message.

```bash
python scripts/generate_summary.py
```

---

## When to Use This Skill

**Use for:**
- New features that touch multiple files
- Features requiring architectural decisions
- Complex integrations with existing code
- Features where requirements are somewhat unclear

**Don't use for:**
- Single-line bug fixes
- Trivial changes
- Well-defined, simple tasks
- Urgent hotfixes

---

## Best Practices

1. **Use the full workflow for complex features**: The 9 phases ensure thorough planning
2. **Answer clarifying questions thoughtfully**: Phase 3 prevents future confusion
3. **Choose architecture deliberately**: Phase 4 gives options for a reason
4. **Don't skip testing**: Phase 7 catches issues before production
5. **Read the suggested files**: Phase 2 identifies key files—read them to understand context
6. **Document as you go**: Phase 8 ensures maintainability

---

## Troubleshooting

| 문제 | 원인 | 해결 |
|------|------|------|
| 탐색 Phase에서 관련 파일 못 찾음 | 검색 범위 부족 | Explore 에이전트로 확장 탐색 |
| 아키텍처 옵션이 1개뿐 | 기존 패턴에 고착 | 최소 2-3개 대안 강제 |
| 구현 후 빌드 실패 | SC/CC 경계, 타입 에러 | 구현 중간중간 빌드 확인 |
| 테스트 작성이 어려움 | 의존성 복잡, 모킹 과다 | TDD 스킬 활용, 통합 테스트 우선 |
| 리뷰에서 대량 수정 요청 | 초기 설계 부실 | Phase 4 아키텍처를 더 상세하게 |
| Phase 스킵 요구 | 사용자가 빠른 구현 원함 | 복잡도 판단 후 Quick 워크플로우 제안 |

## Anti-patterns

| 패턴 | 문제 | 대안 |
|------|------|------|
| 탐색 없이 구현 시작 | 기존 패턴 무시, 중복 코드 | Phase 1-2 탐색 필수 |
| 단일 아키텍처 옵션 | 최적 선택 기회 상실 | 최소 2개 옵션 비교 |
| 테스트 스킵 | 버그 발견 지연 | Phase 7 필수 실행 |
| 과도한 파일 생성 | 코드 분산, 유지보수 어려움 | 기존 파일 수정 우선 |
| 문서화 누락 | 후임자 이해 불가 | Phase 8 필수 실행 |

## References

| 문서 | 경로 | 내용 |
|------|------|------|
| 아키텍처 패턴 | `references/architecture-patterns.md` | 라우트 구조, SC/CC, 상태 관리, API 설계 |
| 품질 체크리스트 | `references/quality-checklist.md` | Phase별 게이트, 코드 리뷰 기준, 기능별 체크 |
