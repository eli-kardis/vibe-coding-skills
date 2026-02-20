---
name: seo-master
description: This skill should be used for Next.js App Router SEO optimization. Use when creating new pages, before deployment, or when the user requests "SEO 점검", "메타태그 확인", "검색엔진 최적화", "시멘틱 HTML 점검", "접근성 점검".
---

# SEO Master

Next.js App Router 프로젝트의 SEO 최적화 점검 스킬

---

## Quick Checklist

### 새 페이지 생성 시
- [ ] metadata 또는 generateMetadata 설정
- [ ] Open Graph 이미지 (1200x630)
- [ ] 페이지별 고유한 title, description
- [ ] sitemap.ts에 페이지 추가

### 배포 전 점검
- [ ] /sitemap.xml 접근 가능
- [ ] /robots.txt 접근 가능
- [ ] OG 이미지 미리보기 테스트
- [ ] Core Web Vitals 점수 확인

---

## Workflow

### Step 1: 기본 설정 확인

```bash
# metadataBase 확인
grep -n "metadataBase" app/layout.tsx

# sitemap, robots 존재 확인
ls app/sitemap.ts app/robots.ts 2>/dev/null
```

### Step 2: OG 이미지 확인

```bash
# OG 이미지 파일 확인
ls public/og.png 2>/dev/null || ls app/opengraph-image.* 2>/dev/null

# openGraph 설정 확인
grep -n "openGraph" app/layout.tsx
```

### Step 3: 구조화 데이터 확인

```bash
# JSON-LD 사용 여부
grep -rn "application/ld+json" --include="*.tsx" | wc -l
```

### Step 4: favicon 확인

```bash
ls app/icon.tsx public/favicon.ico 2>/dev/null
```

### Step 5: I/O 및 캐싱 최적화 점검

SEO 성능에 직결되는 캐싱 전략을 확인합니다.

**체크리스트:**
- [ ] 데이터 페칭 시 `next: { revalidate }` 또는 `cache: 'force-cache'` 사용
- [ ] 불필요한 `cache: 'no-store'` 남용 여부
- [ ] On-Demand Revalidation (`revalidateTag`, `revalidatePath`) 구현
- [ ] 병렬 데이터 페칭 (`Promise.all`) 적용
- [ ] `loading.tsx` 및 `<Suspense>` 활용

```bash
# no-store 남용 확인
grep -rn "no-store\|force-dynamic" --include="*.tsx" --include="*.ts" | wc -l

# loading.tsx 존재 확인
find app -name "loading.tsx" | wc -l

# revalidate 설정 확인
grep -rn "revalidate" --include="*.tsx" --include="*.ts" | head -10
```

### Step 6: 고급 SEO 및 구조화 데이터 점검

리치 스니펫을 위한 고급 SEO 요소를 확인합니다.

**체크리스트:**
- [ ] 고급 JSON-LD 스키마 적용 (Article, BreadcrumbList, FAQ 등)
- [ ] `@graph`로 다중 스키마 연결
- [ ] Canonical URL 설정 (`alternates.canonical`)
- [ ] 리다이렉트 처리 (next.config.js `redirects`)
- [ ] 이미지 alt 텍스트 및 priority 설정
- [ ] 에러 페이지 커스터마이징 (not-found.js, error.js)

```bash
# JSON-LD 스키마 유형 확인
grep -rn "@type" --include="*.tsx" | grep -E "Article|BreadcrumbList|FAQ|LocalBusiness|HowTo"

# Canonical URL 설정 확인
grep -rn "canonical" --include="*.tsx" --include="*.ts" | head -5

# 에러 페이지 확인
ls app/not-found.tsx app/error.tsx 2>/dev/null
```

### Step 7: 시멘틱 HTML 구조 점검

SEO와 접근성에 직결되는 시멘틱 마크업을 확인합니다.

**체크리스트:**

#### Heading 구조
- [ ] 페이지당 `<h1>` 태그 1개 존재
- [ ] h1 → h2 → h3 순차적 계층 유지 (건너뛰기 금지)
- [ ] heading에 페이지 핵심 키워드 포함

#### 랜드마크 태그
- [ ] `<header>` - 헤더 영역
- [ ] `<nav aria-label="...">` - 네비게이션 (여러 개일 경우 각각 구분)
- [ ] `<main>` - 메인 콘텐츠 (페이지당 1개)
- [ ] `<section aria-label="...">` - 논리적 섹션 구분
- [ ] `<article>` - 독립적 콘텐츠 (블로그 포스트 등)
- [ ] `<footer>` - 푸터 영역

#### ARIA 속성
- [ ] 제목이 있는 섹션: `aria-labelledby` 사용
- [ ] 제목이 없는 섹션: `aria-label` 사용
- [ ] 아이콘 버튼: `aria-label` 필수
- [ ] 장식용 요소: `aria-hidden="true"`
- [ ] 외부 링크 아이콘: `aria-hidden="true"` (텍스트와 중복 방지)

```bash
# h1 태그 존재 확인
grep -rn "<h1" --include="*.tsx" app/ components/ | head -10

# nav 태그 사용 확인
grep -rn "<nav" --include="*.tsx" components/layout/

# main 태그 확인
grep -rn "<main" --include="*.tsx" app/

# aria-label 사용 현황
grep -rn "aria-label" --include="*.tsx" | wc -l
```

---

## Report Format

```markdown
# SEO Check Report

## 메타데이터
- metadataBase: ✅/❌
- title 템플릿: ✅/❌

## Open Graph
- OG 이미지: ✅/❌
- openGraph 설정: ✅/❌

## 크롤링
- sitemap.ts: ✅/❌
- robots.ts: ✅/❌

## 구조화 데이터
- JSON-LD: ✅/❌ (N개)

## favicon
- icon: ✅/❌

## I/O 최적화
- 캐싱 전략: ✅/❌
- Streaming SSR: ✅/❌
- 병렬 페칭: ✅/❌

## 고급 구조화 데이터
- JSON-LD 스키마: ✅/❌ (N개)
- @graph 연결: ✅/❌
- Canonical URL: ✅/❌

## 기술적 SEO
- 리다이렉트 설정: ✅/❌
- 이미지 alt: ✅/❌
- 에러 페이지: ✅/❌

## 시멘틱 HTML
- h1 태그: ✅/❌
- Heading 계층: ✅/❌
- nav 태그: ✅/❌
- main 태그: ✅/❌
- section aria-label: ✅/❌

## 권장 조치
1. ...
```

---

## Troubleshooting

### OG 미리보기 안됨
- **원인:** OG 이미지 URL이 절대 경로가 아니거나 metadataBase 미설정
- **해결:** `metadataBase: new URL('https://example.com')` 설정 확인. OG 디버거로 테스트: https://developers.facebook.com/tools/debug/

### sitemap 크롤링 실패
- **원인:** sitemap.ts에서 동적 데이터 fetch 실패, 또는 빌드 시 DB 연결 불가
- **해결:** sitemap 빌드 시 에러 핸들링 추가. `curl -s https://example.com/sitemap.xml | head -20` 으로 확인

### CLS 점수 높음 (>0.1)
- **원인:** 이미지 width/height 미지정, 폰트 FOUT, 동적 콘텐츠 삽입
- **해결:** `next/image`에 width/height 필수 지정. `next/font`로 폰트 최적화. Skeleton UI 적용

### 페이지별 metadata 미적용
- **원인:** 상위 layout.tsx의 metadata가 하위 page를 덮어씀
- **해결:** 각 page.tsx에서 `generateMetadata` 또는 `metadata` export 확인

### JSON-LD 리치 결과 미표시
- **원인:** 필수 속성 누락, 또는 Google에서 아직 크롤링 안됨
- **해결:** Rich Results Test (https://search.google.com/test/rich-results) 로 검증. 크롤링 후 최대 2주 소요

---

## Quick Fix Recipes

```tsx
// 1. metadataBase 설정 (layout.tsx)
export const metadata = {
  metadataBase: new URL('https://example.com'),
};

// 2. 페이지별 동적 metadata
export async function generateMetadata({ params }) {
  const { slug } = await params;
  return { title: `${slug} | SiteName`, description: '...' };
}

// 3. OG 이미지: app/opengraph-image.tsx 파일 생성 -> 자동 OG 이미지

// 4. sitemap.ts 기본 템플릿
export default function sitemap() {
  return [{ url: 'https://example.com', lastModified: new Date() }];
}

// 5. robots.ts 기본 템플릿
export default function robots() {
  return { rules: { userAgent: '*', allow: '/' }, sitemap: 'https://example.com/sitemap.xml' };
}

// 6. JSON-LD 컴포넌트 -> references/structured-data-recipes.md 참조

// 7. Canonical URL
export const metadata = { alternates: { canonical: 'https://example.com/page' } };

// 8. 404 페이지: app/not-found.tsx 생성

// 9. 이미지 alt 일괄 검사
// grep -rn "<img" --include="*.tsx" | grep -v "alt="

// 10. loading.tsx 추가 (Streaming SSR)
// app/[route]/loading.tsx -> Suspense 자동 적용
```

---

## Anti-patterns

| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| 모든 페이지 동일 title/description | 중복 콘텐츠 | 페이지별 고유 metadata |
| OG 이미지 없음 | SNS 공유 시 미리보기 없음 | 1200x630 OG 이미지 필수 |
| sitemap에 404 페이지 포함 | 크롤링 예산 낭비 | 동적 sitemap + 정기 검증 |
| no-store 남용 | 서버 부하, 느린 TTFB | ISR/SSG 우선 적용 |
| heading 계층 건너뛰기 | SEO/접근성 악화 | h1>h2>h3 순차 구조 |

---

## Impact Metrics

| 항목 | 미적용 | 적용 후 | 개선폭 |
|------|:------:|:------:|:------:|
| Lighthouse SEO 점수 | 60~70 | 95~100 | +30pt |
| 크롤링 커버리지 | 40~60% | 95%+ | +40% |
| 리치 결과 노출 | 0 | 5~10 유형 | 클릭률 +20~30% |
| Core Web Vitals (LCP) | 3~5s | <2.5s | 이탈률 -15% |
| OG 미리보기 | 미표시 | 완전 표시 | 공유 클릭률 +40% |

---

## References

- `references/seo-checklist.md` - 상세 체크리스트
- `references/io-optimization.md` - I/O 최적화 가이드
- `references/advanced-json-ld.md` - 고급 JSON-LD 스키마
- `references/technical-seo.md` - 기술적 SEO 가이드
- `references/international-seo.md` - 다국어/다지역 SEO 가이드
- `references/structured-data-recipes.md` - 업종별 JSON-LD 레시피
