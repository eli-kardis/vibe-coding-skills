---
name: performance-checker
description: This skill should be used to check website performance including build errors, broken files, bundle size, and overall health before deployment. Use when the user requests "성능 점검", "빌드 체크", "사이트 검증", "배포 전 점검", or similar performance/health check requests.
---

# Performance Checker

웹사이트의 빌드 상태, 파일 무결성, 성능 지표를 종합적으로 점검하는 스킬

## Overview

이 스킬은 Next.js/React 프로젝트의 배포 전 품질을 보장하기 위해 다음 항목을 점검:

1. **빌드 분석** - TypeScript 오류, 빌드 성공 여부
2. **파일 검증** - 깨진 이미지, 누락된 import, 404 링크
3. **성능 지표** - 번들 크기, 이미지 최적화, 미사용 의존성
4. **코드 품질** - 콘솔 에러 패턴, deprecated API

## Workflow

### Step 1: 빌드 점검

프로덕션 빌드를 실행하여 기본적인 오류를 확인

```bash
npm run build 2>&1 | tee build_output.txt
```

**확인 항목:**
- TypeScript 컴파일 오류
- ESLint 에러/경고
- 빌드 성공 여부
- 정적 페이지 생성 오류

**분석 방법:**
- `error` 키워드가 포함된 라인 추출
- 빌드 결과 요약 (Route 목록, 정적/동적 페이지 수)

### Step 2: 파일 무결성 검증

**깨진 이미지 확인:**
```bash
# public 폴더의 이미지 파일 유효성 검사
find public -type f \( -name "*.png" -o -name "*.jpg" -o -name "*.jpeg" -o -name "*.gif" -o -name "*.webp" -o -name "*.svg" \) -exec file {} \; | grep -v "image\|SVG"
```

**누락된 import 패턴 검색:**
```bash
# 존재하지 않는 파일 import 검색
grep -rn "from ['\"]@/" --include="*.tsx" --include="*.ts" | head -50
```

**404 링크 패턴:**
- `href="/..."` 패턴 중 실제 라우트가 없는 경로 검색
- 외부 링크 중 깨진 URL 패턴 확인

### Step 3: 성능 분석

**번들 크기 확인:**
```bash
# .next 폴더 크기 분석
du -sh .next/
du -sh .next/static/chunks/ 2>/dev/null || echo "No chunks folder"
```

**이미지 최적화 상태:**
```bash
# unoptimized 플래그 사용 현황
grep -rn "unoptimized" --include="*.tsx" --include="*.ts" | wc -l
```

**미사용 의존성:**
- package.json의 dependencies 중 코드에서 import되지 않는 패키지 확인

### Step 4: 코드 품질 점검

**콘솔 에러 패턴:**
```bash
# console.error, console.warn 사용 현황
grep -rn "console\.\(error\|warn\)" --include="*.tsx" --include="*.ts" | grep -v node_modules | head -20
```

**deprecated API 검색:**
```bash
# 일반적인 deprecated 패턴
grep -rn "getInitialProps\|getServerSideProps.*redirect\|UNSAFE_" --include="*.tsx" --include="*.ts" | head -10
```

### Step 5: Core Web Vitals 점검

사용자 경험의 핵심 지표인 LCP, INP, CLS를 측정합니다.

**Lighthouse CLI 설치 및 실행:**
```bash
# Lighthouse CI CLI 설치
npm install -g @lhci/cli

# 프로덕션 빌드 후 로컬 서버 실행
npm run build && npm run start

# 새 터미널에서 CWV 측정
lhci collect --url=http://localhost:3000
```

**Core Web Vitals 임계값:**

| 지표 | Good | Needs Improvement | Poor |
|------|------|-------------------|------|
| LCP (Largest Contentful Paint) | ≤ 2.5초 | 2.5초 ~ 4.0초 | > 4.0초 |
| INP (Interaction to Next Paint) | ≤ 200ms | 200ms ~ 500ms | > 500ms |
| CLS (Cumulative Layout Shift) | ≤ 0.1 | 0.1 ~ 0.25 | > 0.25 |

### Step 6: Lighthouse CI 자동화

CI/CD 파이프라인에 성능 검사를 통합하여 모든 커밋의 성능 영향을 추적합니다.

**GitHub Actions 워크플로우 예시:**
```yaml
# .github/workflows/lighthouse.yml
name: Lighthouse CI
on:
  push:
    branches: [main]
jobs:
  lighthouse:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '20'
          cache: 'npm'
      - run: npm ci
      - run: npm run build
      - run: |
          npm install -g @lhci/cli@0.12.0
          lhci autorun
```

**lighthouserc.json 설정:**
```json
{
  "ci": {
    "collect": {
      "startServerCommand": "npm run start",
      "url": ["http://localhost:3000"]
    },
    "assert": {
      "assertions": {
        "categories:performance": ["warn", { "minScore": 0.9 }],
        "categories:accessibility": ["error", { "minScore": 1 }]
      }
    },
    "upload": {
      "target": "temporary-public-storage"
    }
  }
}
```

## Report Format

점검 완료 후 다음 형식으로 보고:

```markdown
# 🔍 Performance Check Report

## 빌드 상태
- ✅/❌ 빌드 성공 여부
- 오류 수: N개
- 경고 수: N개

## 파일 검증
- ✅/❌ 이미지 무결성
- ✅/❌ Import 검증
- 깨진 파일: N개

## 성능 지표
- 번들 크기: X MB
- 최적화되지 않은 이미지: N개
- 미사용 의존성: N개

## Core Web Vitals
| 지표 | 점수 | 상태 |
|------|------|------|
| LCP | X.X초 | ✅/⚠️/❌ |
| INP | Xms | ✅/⚠️/❌ |
| CLS | 0.XX | ✅/⚠️/❌ |

## 코드 품질
- console.error/warn: N개
- deprecated API: N개

## 권장 조치
1. [우선순위 높음] ...
2. [우선순위 중간] ...
3. [우선순위 낮음] ...
```

## References

- `references/checklist.md` - 상세 체크리스트
- `references/core-web-vitals.md` - LCP/INP/CLS 심층 가이드
- `references/bundle-optimization.md` - 번들 최적화 전략
- `references/lighthouse-ci.md` - CI 파이프라인 통합

## Quick Commands

빠른 점검을 위한 명령어:

```bash
# 전체 점검
npm run build && echo "✅ Build passed" || echo "❌ Build failed"

# 이미지만 점검
find public -type f \( -name "*.png" -o -name "*.jpg" \) -exec file {} \;

# 번들 크기
du -sh .next/static/chunks/
```

---

## Troubleshooting

| 문제 | 원인 | 해결 |
|------|------|------|
| 빌드 성공하는데 성능 낮음 | 번들 크기, 이미지 미최적화 | bundle-optimization 참조 |
| 번들 크기 측정 불일치 | .next 캐시, 이전 빌드 잔존 | rm -rf .next 후 재빌드 |
| Lighthouse 점수 변동 | 네트워크/서버 상태 영향 | 3회 측정 중앙값 사용 |
| CWV 측정 안됨 | 로컬 환경 한계 | Lighthouse CI로 일관된 환경 |
| 이미지 최적화 감지 안됨 | CDN 이미지, 외부 URL | next.config.js images.domains 확인 |
| 의존성 분석 오차 | 동적 import, 조건부 사용 | depcheck --ignores로 예외 설정 |

## Anti-patterns

| 패턴 | 문제 | 대안 |
|------|------|------|
| 점수만 보고 판단 | 실제 UX와 괴리 | 실사용자 CWV 데이터 참조 |
| 모든 이미지 eager 로딩 | LCP 외 이미지도 즉시 로드 | LCP만 priority, 나머지 lazy |
| 대용량 라이브러리 유지 | "나중에 쓸 수도" | 미사용 시 제거, 필요 시 재설치 |
| CSS-in-JS 런타임 비용 무시 | 렌더링 지연 | Tailwind 또는 CSS Modules |
| 성능 점검 배포 직전만 | 문제 누적 후 발견 | CI에 Lighthouse CI 통합 |

## References

| 문서 | 경로 | 내용 |
|------|------|------|
| 번들 최적화 | `references/bundle-optimization.md` | 트리쉐이킹, dynamic import, 대안 라이브러리 |
| 점검 체크리스트 | `references/checklist.md` | 빌드/번들/이미지/의존성 체크 |
| Core Web Vitals | `references/core-web-vitals.md` | LCP, FID, CLS 기준과 최적화 |
| Lighthouse CI | `references/lighthouse-ci.md` | GitHub Actions 통합, 임계값 설정 |
