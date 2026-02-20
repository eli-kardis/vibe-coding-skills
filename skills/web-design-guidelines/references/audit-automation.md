# Audit Automation Guide

web-design-guidelines의 100+ 규칙을 자동화하고 CI/CD에 통합하는 가이드.

---

## 자동화 가능한 규칙 분류

### Level 1: 정규식 기반 (즉시 자동화)

```bash
# A01: div에 onClick 사용 감지
grep -rn '<div.*onClick' --include="*.tsx" app/ components/

# A20: outline: none 감지
grep -rn 'outline:\s*none\|outline:\s*0' --include="*.tsx" --include="*.css"

# A30: img에 alt 누락 감지
grep -rn '<img\b' --include="*.tsx" | grep -v 'alt='

# F01: input에 label 연결 확인
grep -rn '<input' --include="*.tsx" | grep -v 'id=' | grep -v 'aria-label'

# F02: placeholder만 사용하는 input 감지
grep -rn 'placeholder=' --include="*.tsx" | grep -v 'aria-label\|htmlFor\|<label'

# M01: prefers-reduced-motion 미사용 확인
grep -rn 'transition\|animation' --include="*.css" --include="*.tsx" | head -5
grep -rn 'prefers-reduced-motion' --include="*.css" --include="*.tsx" | wc -l

# X01: user-scalable=no 감지
grep -rn 'user-scalable.*no' --include="*.tsx" --include="*.html"

# X06: !important 과용
grep -rn '!important' --include="*.css" --include="*.tsx" | wc -l
```

### Level 2: AST 분석 기반 (ESLint 플러그인)

```json
// .eslintrc.json
{
  "extends": [
    "plugin:jsx-a11y/recommended"
  ],
  "plugins": ["jsx-a11y"],
  "rules": {
    // A01: 클릭 가능 div 금지
    "jsx-a11y/click-events-have-key-events": "error",
    "jsx-a11y/no-static-element-interactions": "error",

    // A02: heading 레벨 건너뛰기
    "jsx-a11y/heading-has-content": "error",

    // A10: aria-label 중복 경고
    "jsx-a11y/aria-props": "error",

    // A21: tabindex > 0 금지
    "jsx-a11y/tabindex-no-positive": "error",

    // A30: img alt 필수
    "jsx-a11y/alt-text": "error",

    // A33: 자동재생 금지
    "jsx-a11y/media-has-caption": "warn",

    // F01: label 연결
    "jsx-a11y/label-has-associated-control": "error",

    // R10: key prop
    "react/jsx-key": "error",

    // R04: controlled input
    "react/no-unescaped-entities": "error"
  }
}
```

### Level 3: 런타임 분석 (Playwright + axe-core)

```typescript
// e2e/audit.spec.ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const pages = ['/', '/about', '/pricing', '/blog'];

for (const pagePath of pages) {
  test(`accessibility audit: ${pagePath}`, async ({ page }) => {
    await page.goto(pagePath);

    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21aa'])
      .analyze();

    expect(results.violations).toEqual([]);
  });
}
```

---

## 자동 감사 스크립트

### 통합 감사 실행기

```bash
#!/bin/bash
# scripts/audit.sh - 웹 디자인 가이드라인 자동 감사

set -euo pipefail

PROJECT_DIR="${1:-.}"
REPORT_FILE="audit-report.md"
ERRORS=0
WARNINGS=0

echo "# Web Design Guidelines Audit Report" > "$REPORT_FILE"
echo "Date: $(date '+%Y-%m-%d %H:%M')" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# ─── 접근성 검사 ────────────────────────────────
echo "## Accessibility" >> "$REPORT_FILE"

# A01: div onClick
count=$(grep -rn '<div.*onClick' --include="*.tsx" "$PROJECT_DIR/app" "$PROJECT_DIR/components" 2>/dev/null | wc -l | tr -d ' ')
if [ "$count" -gt 0 ]; then
  echo "[FAIL] A01: $count개의 클릭 가능한 div 발견 → button 또는 a로 변경" >> "$REPORT_FILE"
  ERRORS=$((ERRORS + count))
else
  echo "[PASS] A01: 클릭 가능한 div 없음" >> "$REPORT_FILE"
fi

# A20: outline 제거
count=$(grep -rn 'outline:\s*none\|outline:\s*0' --include="*.tsx" --include="*.css" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$count" -gt 0 ]; then
  echo "[FAIL] A20: $count개의 outline 제거 발견 → 대체 포커스 스타일 필요" >> "$REPORT_FILE"
  ERRORS=$((ERRORS + count))
else
  echo "[PASS] A20: outline 제거 없음" >> "$REPORT_FILE"
fi

# A30: img alt
count=$(grep -rn '<img\b' --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | grep -v 'alt=' | wc -l | tr -d ' ')
if [ "$count" -gt 0 ]; then
  echo "[FAIL] A30: $count개의 img에 alt 속성 누락" >> "$REPORT_FILE"
  ERRORS=$((ERRORS + count))
else
  echo "[PASS] A30: 모든 img에 alt 있음" >> "$REPORT_FILE"
fi

# ─── 폼 검사 ────────────────────────────────────
echo "" >> "$REPORT_FILE"
echo "## Forms" >> "$REPORT_FILE"

# F10-F15: autocomplete 검사
input_count=$(grep -rn '<input' --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
auto_count=$(grep -rn 'autoComplete\|autocomplete' --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$input_count" -gt 0 ] && [ "$auto_count" -eq 0 ]; then
  echo "[WARN] F10-F15: $input_count개 input 중 autocomplete 설정 없음" >> "$REPORT_FILE"
  WARNINGS=$((WARNINGS + 1))
else
  echo "[PASS] F10-F15: autocomplete 사용 중 ($auto_count개)" >> "$REPORT_FILE"
fi

# ─── 애니메이션 검사 ──────────────────────────────
echo "" >> "$REPORT_FILE"
echo "## Animation" >> "$REPORT_FILE"

# M01: prefers-reduced-motion
anim_count=$(grep -rn 'transition\|animation\|@keyframes' --include="*.css" --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
motion_count=$(grep -rn 'prefers-reduced-motion' --include="*.css" --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$anim_count" -gt 0 ] && [ "$motion_count" -eq 0 ]; then
  echo "[FAIL] M01: 애니메이션 $anim_count개 있지만 prefers-reduced-motion 미지원" >> "$REPORT_FILE"
  ERRORS=$((ERRORS + 1))
else
  echo "[PASS] M01: prefers-reduced-motion 지원 ($motion_count개)" >> "$REPORT_FILE"
fi

# M02: transition: all
count=$(grep -rn 'transition:\s*all\|transition:all' --include="*.css" --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$count" -gt 0 ]; then
  echo "[WARN] M02: $count개의 transition: all → 명시적 속성 지정 권장" >> "$REPORT_FILE"
  WARNINGS=$((WARNINGS + count))
else
  echo "[PASS] M02: transition: all 없음" >> "$REPORT_FILE"
fi

# ─── 안티패턴 검사 ──────────────────────────────
echo "" >> "$REPORT_FILE"
echo "## Anti-patterns" >> "$REPORT_FILE"

# X01: user-scalable=no
count=$(grep -rn 'user-scalable.*no' --include="*.tsx" --include="*.html" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$count" -gt 0 ]; then
  echo "[FAIL] X01: user-scalable=no 발견 → 접근성 위반" >> "$REPORT_FILE"
  ERRORS=$((ERRORS + count))
fi

# X06: !important 과용
count=$(grep -rn '!important' --include="*.css" --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$count" -gt 5 ]; then
  echo "[WARN] X06: !important $count회 사용 → 5회 이하 권장" >> "$REPORT_FILE"
  WARNINGS=$((WARNINGS + 1))
else
  echo "[PASS] X06: !important 사용 적정 ($count회)" >> "$REPORT_FILE"
fi

# X07: z-index 과용
count=$(grep -rn 'z-index:\s*[0-9]\{4,\}' --include="*.css" --include="*.tsx" "$PROJECT_DIR" 2>/dev/null | grep -v 'node_modules' | wc -l | tr -d ' ')
if [ "$count" -gt 0 ]; then
  echo "[WARN] X07: z-index 9999+ $count개 → z-index 관리 체계 필요" >> "$REPORT_FILE"
  WARNINGS=$((WARNINGS + count))
fi

# ─── 요약 ──────────────────────────────────────
echo "" >> "$REPORT_FILE"
echo "## Summary" >> "$REPORT_FILE"
echo "- Errors: $ERRORS" >> "$REPORT_FILE"
echo "- Warnings: $WARNINGS" >> "$REPORT_FILE"

if [ "$ERRORS" -eq 0 ]; then
  echo "- Status: PASS" >> "$REPORT_FILE"
else
  echo "- Status: FAIL ($ERRORS errors)" >> "$REPORT_FILE"
fi

echo ""
echo "Audit complete. Report: $REPORT_FILE"
echo "Errors: $ERRORS, Warnings: $WARNINGS"
exit $ERRORS
```

---

## CI/CD 통합

### GitHub Actions

```yaml
# .github/workflows/design-audit.yml
name: Design Guidelines Audit
on:
  pull_request:
    paths:
      - 'app/**'
      - 'components/**'
      - '*.css'

jobs:
  lint-a11y:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm eslint --ext .tsx,.ts app/ components/ --format json --output-file eslint-report.json
      - name: Check a11y violations
        run: |
          errors=$(jq '[.[] | .errorCount] | add' eslint-report.json)
          if [ "$errors" -gt 0 ]; then
            echo "::error::$errors accessibility violations found"
            exit 1
          fi

  axe-audit:
    runs-on: ubuntu-latest
    needs: lint-a11y
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: pnpm install --frozen-lockfile
      - run: pnpm exec playwright install --with-deps chromium
      - run: pnpm build
      - run: pnpm exec playwright test e2e/audit.spec.ts
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: audit-report
          path: playwright-report/
```

### Pre-commit Hook

```bash
#!/bin/bash
# .husky/pre-commit

# 빠른 접근성 체크 (변경된 파일만)
changed_files=$(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(tsx|jsx)$')

if [ -n "$changed_files" ]; then
  echo "Running accessibility quick check..."

  for file in $changed_files; do
    # img alt 누락
    if grep -q '<img\b' "$file" && ! grep -q 'alt=' "$file"; then
      echo "ERROR: $file - img에 alt 속성 누락"
      exit 1
    fi

    # outline: none
    if grep -q 'outline:\s*none' "$file"; then
      echo "ERROR: $file - outline: none 사용 금지"
      exit 1
    fi
  done

  echo "Accessibility check passed"
fi
```

---

## ESLint 커스텀 규칙 작성

### 터치 타겟 크기 검증

```typescript
// eslint-rules/touch-target-size.ts
import { ESLintUtils } from '@typescript-eslint/utils';

export default ESLintUtils.RuleCreator.withoutDocs({
  meta: {
    type: 'problem',
    messages: {
      tooSmall: '터치 타겟이 44px 미만입니다. min-h-[44px] min-w-[44px] 추가하세요.',
    },
    schema: [],
  },
  defaultOptions: [],
  create(context) {
    return {
      JSXOpeningElement(node) {
        const tagName = node.name.type === 'JSXIdentifier' ? node.name.name : '';
        if (!['button', 'a', 'input'].includes(tagName)) return;

        const classAttr = node.attributes.find(
          (attr) => attr.type === 'JSXAttribute' && attr.name.name === 'className'
        );

        if (!classAttr) {
          context.report({ node, messageId: 'tooSmall' });
        }
      },
    };
  },
});
```

---

## 보고서 형식

### JSON 출력 (CI 파싱용)

```json
{
  "timestamp": "2026-02-13T10:00:00Z",
  "project": "my-app",
  "summary": {
    "total": 120,
    "pass": 105,
    "fail": 10,
    "warn": 5,
    "score": 87.5
  },
  "categories": {
    "accessibility": { "pass": 25, "fail": 3, "warn": 2 },
    "forms": { "pass": 12, "fail": 2, "warn": 1 },
    "animation": { "pass": 8, "fail": 0, "warn": 1 },
    "performance": { "pass": 15, "fail": 2, "warn": 0 },
    "react": { "pass": 20, "fail": 1, "warn": 0 },
    "anti-patterns": { "pass": 25, "fail": 2, "warn": 1 }
  },
  "violations": [
    {
      "rule": "A01",
      "severity": "error",
      "file": "src/components/Card.tsx",
      "line": 23,
      "message": "클릭 가능한 div → button 사용"
    }
  ]
}
```

### Markdown 출력 (PR 코멘트용)

```markdown
## Design Guidelines Audit

| Category | Pass | Fail | Warn | Score |
|----------|:----:|:----:|:----:|:-----:|
| Accessibility | 25 | 3 | 2 | 83% |
| Forms | 12 | 2 | 1 | 80% |
| Animation | 8 | 0 | 1 | 100% |
| Performance | 15 | 2 | 0 | 88% |
| React | 20 | 1 | 0 | 95% |
| Anti-patterns | 25 | 2 | 1 | 89% |
| **Total** | **105** | **10** | **5** | **87.5%** |

### Top Issues
1. [A01] Card.tsx:23 - 클릭 가능한 div
2. [F01] Form.tsx:45 - label 미연결 input
3. [P12] Hero.tsx:12 - 이미지 width/height 미지정
```

---

## 점진적 도입 전략

### Phase 1: 모니터링만 (1주)

- `--warn-only` 모드로 실행
- PR에 리포트 코멘트만 추가
- 기존 위반사항 파악

### Phase 2: 신규 코드 차단 (2주)

- 변경된 파일만 검사
- 새 위반은 PR 차단
- 기존 위반은 허용

### Phase 3: 전체 적용 (4주)

- 모든 파일 검사
- 위반 시 PR 차단
- 기존 위반 백로그 생성

### Phase 4: 자동 수정 (8주)

- ESLint `--fix` 가능한 규칙 자동 수정
- Codemod 작성 (대량 변환)

---

## 성능 벤치마크

| 검사 방법 | 100 파일 | 500 파일 | 1000 파일 |
|----------|:--------:|:--------:|:---------:|
| grep 기반 | 2초 | 5초 | 10초 |
| ESLint | 8초 | 25초 | 50초 |
| axe-core (5 페이지) | 15초 | 15초 | 15초 |
| 전체 (grep + ESLint + axe) | 25초 | 45초 | 75초 |
