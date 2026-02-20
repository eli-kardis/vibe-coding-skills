---
name: skill-creator
description: Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Claude's capabilities with specialized knowledge, workflows, or tool integrations.
---

# Skill Creator

This skill provides guidance for creating effective skills.

## About Skills

Skills are modular, self-contained packages that extend Claude's capabilities by providing
specialized knowledge, workflows, and tools. Think of them as "onboarding guides" for specific
domains or tasks—they transform Claude from a general-purpose agent into a specialized agent
equipped with procedural knowledge that no model can fully possess.

### What Skills Provide

1. Specialized workflows - Multi-step procedures for specific domains
2. Tool integrations - Instructions for working with specific file formats or APIs
3. Domain expertise - Company-specific knowledge, schemas, business logic
4. Bundled resources - Scripts, references, and assets for complex and repetitive tasks

### Anatomy of a Skill

Every skill consists of a required SKILL.md file and optional bundled resources:

```
skill-name/
├── SKILL.md (required)
│   ├── YAML frontmatter metadata (required)
│   │   ├── name: (required)
│   │   └── description: (required)
│   └── Markdown instructions (required)
└── Bundled Resources (optional)
    ├── scripts/          - Executable code (Python/Bash/etc.)
    ├── references/       - Documentation intended to be loaded into context as needed
    └── assets/           - Files used in output (templates, icons, fonts, etc.)
```

#### SKILL.md (required)

**Metadata Quality:** The `name` and `description` in YAML frontmatter determine when Claude will use the skill. Be specific about what the skill does and when to use it. Use the third-person (e.g. "This skill should be used when..." instead of "Use this skill when...").

#### Bundled Resources (optional)

##### Scripts (`scripts/`)

Executable code (Python/Bash/etc.) for tasks that require deterministic reliability or are repeatedly rewritten.

- **When to include**: When the same code is being rewritten repeatedly or deterministic reliability is needed
- **Example**: `scripts/rotate_pdf.py` for PDF rotation tasks
- **Benefits**: Token efficient, deterministic, may be executed without loading into context

##### References (`references/`)

Documentation and reference material intended to be loaded as needed into context to inform Claude's process and thinking.

- **When to include**: For documentation that Claude should reference while working
- **Best practice**: If files are large (>10k words), include grep search patterns in SKILL.md
- **Avoid duplication**: Information should live in either SKILL.md or references files, not both

##### Assets (`assets/`)

Files not intended to be loaded into context, but rather used within the output Claude produces.

- **When to include**: When the skill needs files that will be used in the final output
- **Examples**: Templates, images, icons, boilerplate code, fonts

### Progressive Disclosure Design Principle

Skills use a three-level loading system to manage context efficiently:

1. **Metadata (name + description)** - Always in context (~100 words)
2. **SKILL.md body** - When skill triggers (<5k words)
3. **Bundled resources** - As needed by Claude (Unlimited*)

## Skill Creation Process

### Step 1: Understanding the Skill with Concrete Examples

Clearly understand concrete examples of how the skill will be used. Ask:
- "What functionality should the skill support?"
- "Can you give examples of how this skill would be used?"
- "What would a user say that should trigger this skill?"

### Step 2: Planning the Reusable Skill Contents

Analyze each example to identify what scripts, references, and assets would be helpful.

### Step 3: Initializing the Skill

Run the init script to generate a template:

```bash
scripts/init_skill.py <skill-name> --path <output-directory>
```

### Step 4: Edit the Skill

Write using **imperative/infinitive form** (verb-first instructions). Answer:
1. What is the purpose of the skill?
2. When should the skill be used?
3. How should Claude use the skill?

### Step 5: Packaging a Skill

```bash
scripts/package_skill.py <path/to/skill-folder>
```

### Step 6: Iterate

Use the skill on real tasks, notice struggles, update, and test again.

---

## Troubleshooting

### 트리거 미작동 (스킬이 활성화 안됨)
- **원인:** description의 키워드가 너무 모호하거나 다른 스킬과 충돌
- **해결:** description에 정확한 트리거 문구 3개 이상 명시. "This skill should be used when..." 형식 사용

### 스킬 간 충돌
- **원인:** 두 스킬의 description이 비슷한 키워드 포함
- **해결:** 각 스킬의 트리거 범위를 명확히 구분. 더 구체적인 키워드 사용

### references 파일 로드 안됨
- **원인:** SKILL.md에서 잘못된 경로 참조, 파일 미존재
- **해결:** SKILL.md의 References 섹션에서 정확한 상대 경로 확인. `ls references/` 로 파일 존재 검증

### scripts 실행 에러
- **원인:** 실행 권한 없음, Python/Node 의존성 부족
- **해결:** `chmod +x scripts/*`. 필요한 의존성을 scripts/ 또는 README에 명시

### init_skill.py 경로 오류
- **원인:** 스킬 출력 디렉토리가 존재하지 않음
- **해결:** `--path` 인자에 존재하는 디렉토리 지정. `~/.claude/skills/` 기본 경로 사용

---

## S-Grade Quality Checklist

스킬이 S등급(9.5+)에 도달했는지 확인하는 10가지 체크포인트:

| # | 항목 | 기준 |
|---|------|------|
| 1 | SKILL.md 분량 | 150~250줄 |
| 2 | description 트리거 | 구체적 키워드 3개 이상 |
| 3 | references/ 파일 수 | 3개 이상, 각 200줄+ |
| 4 | Troubleshooting | 5개 이상 시나리오 |
| 5 | Anti-patterns | 5개 이상 명시 |
| 6 | Before/After 예시 | 3개 이상 |
| 7 | 정량적 기준 | 수치 포함 (줄 수, 시간, 점수 등) |
| 8 | 검증 단계 | 각 Phase에 검증 포함 |
| 9 | 금지 사항 | 명확히 정의 |
| 10 | Report Format | 출력 형식 정의 |

---

## References

- `references/skill-design-patterns.md` - 5가지 아키타입, 안티패턴 10가지, Before/After
- `references/example-skills.md` - 소/중/대형 완전한 예제 스킬 3개
