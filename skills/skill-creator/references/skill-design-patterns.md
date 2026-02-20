# Skill Design Patterns

효과적인 스킬 설계를 위한 아키타입, 안티패턴, 품질 체크리스트.

---

## 1. 스킬 아키타입 5가지

### Type 1: Knowledge (지식형)

지식과 참조 자료를 제공하는 스킬. Claude가 참고하여 더 나은 결과를 생성.

```
skill-name/
├── SKILL.md           # 핵심 규칙 요약 + references 안내
├── references/
│   ├── guide.md       # 상세 가이드
│   ├── patterns.md    # 패턴 모음
│   └── checklist.md   # 체크리스트
```

**SKILL.md 템플릿:**

```markdown
---
name: knowledge-skill
description: [도메인] 관련 지식을 제공하여 [목적]을 달성. [트리거 키워드].
---

# [Skill Name]

## Quick Reference
- 핵심 규칙 5~10개 (간결하게)

## Workflow
1. 상황 파악
2. references/ 참조
3. 규칙 적용
4. 검증

## References
- `references/guide.md` - 상세 가이드
- `references/patterns.md` - 코드 패턴
```

**예시:** react-best-practices, supabase-postgres, seo-master

---

### Type 2: Workflow (절차형)

정해진 단계를 순서대로 실행하는 스킬.

```
skill-name/
├── SKILL.md           # 단계별 절차 정의
└── references/
    └── troubleshooting.md  # 문제 해결
```

**SKILL.md 템플릿:**

```markdown
---
name: workflow-skill
description: [작업]을 [N]단계로 체계적으로 수행. [트리거 키워드].
---

# [Skill Name]

## Phase 1: [단계명]
실행할 작업과 검증 조건.

## Phase 2: [단계명]
이전 단계 결과를 기반으로 실행.

## Phase 3: [단계명]
최종 결과 생성 + 검증.

## 금지 사항
- 건너뛸 수 없는 단계
- 위험한 작업
```

**예시:** commit, systematic-debugging, deploy-safety-guard

---

### Type 3: Tool Wrapper (도구 래핑형)

외부 도구/CLI를 감싸서 쉽게 사용할 수 있게 하는 스킬.

```
skill-name/
├── SKILL.md           # 도구 사용법 + 일반적 패턴
├── scripts/
│   └── tool.sh        # 도구 실행 스크립트
└── references/
    └── commands.md    # 전체 명령어 레퍼런스
```

**SKILL.md 템플릿:**

```markdown
---
name: tool-wrapper
description: [도구명]을 활용한 [목적]. [트리거 키워드].
---

# [Skill Name]

## Prerequisites
도구 설치 확인 + 설치 방법.

## Quick Start
가장 흔한 3가지 사용 사례.

## Common Workflows
시나리오별 사용 패턴.

## When to Use
이 도구 vs 대안 비교.

## Resources
- `references/commands.md` - 전체 명령어
```

**예시:** agent-browser, vercel-deploy-claimable, webapp-testing

---

### Type 4: Orchestrator (오케스트레이션형)

여러 단계/도구를 조합하여 복잡한 작업을 수행하는 스킬.

```
skill-name/
├── SKILL.md           # 전체 흐름 + 의사결정 트리
├── scripts/
│   ├── step1.sh
│   └── step2.py
└── references/
    ├── strategy.md    # 전략 가이드
    └── fallback.md    # 대안 전략
```

**SKILL.md 템플릿:**

```markdown
---
name: orchestrator-skill
description: [복잡한 작업]을 체계적으로 수행. 여러 도구와 단계를 조합. [트리거 키워드].
---

# [Skill Name]

## Decision Tree
상황별 어떤 전략/도구를 사용할지 판단.

## Full Workflow
전체 실행 흐름 (분기 포함).

## Fallback Strategies
실패 시 대안.

## Report Format
결과 출력 형식.
```

**예시:** site-auditor, feature-dev, orchestrate

---

### Type 5: Guard (방어형)

위험한 작업을 방지하거나 품질을 보장하는 스킬.

```
skill-name/
├── SKILL.md           # 검증 규칙 + 금지 사항
└── references/
    └── rules.md       # 상세 규칙
```

**SKILL.md 템플릿:**

```markdown
---
name: guard-skill
description: [대상]의 [품질/안전]을 검증. [트리거 키워드].
---

# [Skill Name]

## Checklist
필수 검증 항목.

## Rules
위반 시 중단되는 규칙.

## Report Format
검증 결과 형식.
```

**예시:** deploy-safety-guard, web-design-guidelines

---

## 2. 안티패턴 10가지

### 1. 너무 넓은 트리거

```yaml
# Bad: 모든 대화에서 발동
description: Use this skill to help with coding tasks.

# Good: 명확한 트리거 조건
description: This skill should be used for Next.js App Router SEO optimization.
  Use when the user requests "SEO 점검", "메타태그 확인".
```

### 2. SKILL.md에 모든 것을 담기

```
# Bad: 500줄짜리 SKILL.md
# 컨텍스트 윈도우 낭비

# Good: SKILL.md는 200줄 이내
# 상세 내용은 references/에 분리
```

### 3. 하드코딩된 경로

```markdown
# Bad
scripts/deploy.sh는 /Users/john/project에서 실행

# Good
scripts/deploy.sh는 현재 디렉토리에서 실행
```

### 4. references/ 미활용

```
# Bad: SKILL.md만 존재 (200줄 미만)
skill/
└── SKILL.md  # 모든 지식을 여기에

# Good: 깊이 있는 references
skill/
├── SKILL.md            # 핵심만 (150줄)
├── references/
│   ├── patterns.md     # 코드 패턴 (300줄)
│   ├── troubleshooting.md  # 문제 해결 (200줄)
│   └── examples.md     # 예시 (250줄)
```

### 5. 검증 없는 워크플로우

```markdown
# Bad: 결과 검증 없음
## Step 3: 배포
배포 스크립트를 실행한다.

# Good: 각 단계에 검증 포함
## Step 3: 배포
배포 스크립트를 실행한다.

### 검증
- 배포 URL 접근 가능 확인
- HTTP 200 응답 확인
- 주요 기능 스모크 테스트
```

### 6. 트러블슈팅 누락

```markdown
# Bad: 문제가 생기면 알아서...

# Good: 흔한 문제와 해결책
## Troubleshooting
### 빌드 실패
원인: node_modules 캐시 문제
해결: `rm -rf node_modules && npm install`
```

### 7. Before/After 예시 부재

```markdown
# Bad: 규칙만 나열
- 컴포넌트는 작게 유지

# Good: 구체적 변환 예시
### Before (나쁜 예)
500줄짜리 모놀리식 컴포넌트

### After (좋은 예)
100줄 이하 컴포넌트 5개로 분리
```

### 8. 정량적 기준 없음

```markdown
# Bad: "성능이 좋아야 한다"

# Good: "LCP 2.5초 이하, CLS 0.1 이하, FID 100ms 이하"
```

### 9. 스킬 간 중복

```
# Bad: seo-skill과 performance-skill 모두 Core Web Vitals 설명
# 두 곳 다 업데이트해야 하므로 불일치 발생

# Good: 한 곳에서만 정의, 다른 스킬에서 참조
```

### 10. 과도한 스크립트 의존

```
# Bad: 모든 로직이 스크립트에
# Claude가 상황에 맞게 변형 불가

# Good: 스크립트는 반복 작업만
# 판단/변형이 필요한 것은 SKILL.md에 가이드
```

---

## 3. Before/After: 나쁜 스킬 → 좋은 스킬

### Before (C등급)

```
my-skill/
└── SKILL.md  (50줄)
```

```markdown
---
name: my-skill
description: A skill for doing stuff.
---

# My Skill

Do the thing. Check the code. Make it better.

## Steps
1. Read the code
2. Fix it
3. Done
```

### After (S등급)

```
my-skill/
├── SKILL.md  (180줄)
├── references/
│   ├── patterns.md        (300줄)
│   ├── troubleshooting.md (200줄)
│   └── checklist.md       (150줄)
└── scripts/
    └── validate.sh
```

```markdown
---
name: my-skill
description: This skill should be used for [specific task] in [specific context].
  Use when the user requests "[trigger1]", "[trigger2]", "[trigger3]".
---

# My Skill

[한 줄 설명]

## Quick Checklist
- [ ] 항목 1
- [ ] 항목 2

## Workflow

### Phase 1: 분석
구체적 분석 단계 + 검증 기준

### Phase 2: 실행
구체적 실행 단계 + Before/After 예시

### Phase 3: 검증
결과 확인 + 정량 기준

## Troubleshooting
### 문제 1: [설명]
원인 / 해결 / 예방

## Anti-patterns
| 안티패턴 | 문제 | 해결 |
|----------|------|------|

## References
- `references/patterns.md` - 코드 패턴 모음
- `references/troubleshooting.md` - 상세 문제 해결
```

---

## 4. 스킬 테스트 방법

### 수동 트리거 테스트

```
1. 트리거 키워드로 스킬이 활성화되는지 확인
   - 정확한 키워드: "SEO 점검" → seo-master 활성화
   - 유사 키워드: "검색엔진 최적화" → seo-master 활성화
   - 관련 없는 키워드: "CSS 수정" → seo-master 비활성화

2. 워크플로우가 올바르게 실행되는지 확인
   - 각 Phase가 순서대로 실행
   - 검증 단계가 스킵되지 않음
   - 결과 포맷이 일관적

3. 엣지 케이스 확인
   - 빈 프로젝트에서 실행
   - 이미 완벽한 프로젝트에서 실행
   - 오류 상황에서 graceful 처리
```

### 품질 체크리스트

- [ ] description에 트리거 조건 3개 이상 명시
- [ ] SKILL.md 200줄 이내
- [ ] references/ 파일 각각 200줄 이상
- [ ] Troubleshooting 섹션 존재 (5개 이상 시나리오)
- [ ] Anti-patterns 섹션 존재
- [ ] Before/After 예시 3개 이상
- [ ] 정량적 기준 포함
- [ ] 검증 단계가 모든 Phase에 존재
- [ ] 금지 사항 명시
- [ ] 보고서/결과 포맷 정의

---

## 5. 스킬 간 의존성 관리

### 독립형 (권장)

```
# 각 스킬이 자체 완결적
seo-master/       # SEO만 담당
commit/           # 커밋만 담당
webapp-testing/   # 테스트만 담당
```

### 조합형

```
# 상위 스킬이 하위 스킬을 참조
site-auditor/
└── SKILL.md
    # "seo-master 스킬의 워크플로우를 실행"
    # "deploy-safety-guard 스킬의 체크리스트를 확인"
```

### 의존성 규칙

1. 하위 → 상위 참조 금지 (순환 방지)
2. 같은 레벨 간 약한 참조만 허용
3. 조합 스킬은 하위 스킬 없이도 동작 가능해야 함

---

## 6. S등급 품질 기준

| 항목 | C등급 | A등급 | S등급 |
|------|-------|-------|-------|
| SKILL.md | <100줄 | 100~200줄 | 150~250줄 |
| references/ | 없음 | 1~2파일 | 3+파일, 각 200줄+ |
| scripts/ | 없음 | 선택적 | 검증 스크립트 포함 |
| Troubleshooting | 없음 | 3개 | 5+개 |
| Before/After | 없음 | 1~2개 | 3+개 |
| 정량 기준 | 없음 | 일부 | 주요 항목 모두 |
| 안티패턴 | 없음 | 3개 | 5+개 |
| 검증 단계 | 없음 | 최종만 | 모든 Phase |
