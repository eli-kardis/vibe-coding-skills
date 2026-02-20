# Pre-Deploy Checklist

배포 전 검증 체크리스트 30항목 + 프레임워크별 빌드 검증.

---

## 1. 배포 전 체크리스트 (30항목)

### 빌드 검증 (필수)

| # | 항목 | 검증 방법 |
|---|------|----------|
| 1 | 빌드 성공 | `npm run build` 에러 없음 |
| 2 | TypeScript 에러 없음 | `npx tsc --noEmit` |
| 3 | Lint 통과 | `npx eslint .` |
| 4 | 테스트 통과 | `npm test` |
| 5 | 빌드 경고 확인 | 빌드 출력에서 warning 리뷰 |

### 환경변수 (필수)

| # | 항목 | 검증 방법 |
|---|------|----------|
| 6 | 필수 환경변수 설정 | 아래 검증 스크립트 실행 |
| 7 | NEXT_PUBLIC_ 접두사 확인 | 클라이언트 변수에 접두사 존재 |
| 8 | 프로덕션 값 설정 | 개발용 URL(localhost) 없음 |
| 9 | 시크릿 노출 안됨 | 코드에 하드코딩 없음 |
| 10 | .env가 gitignore에 포함 | `grep .env .gitignore` |

### 기능 검증 (필수)

| # | 항목 | 검증 방법 |
|---|------|----------|
| 11 | 핵심 페이지 렌더링 | /, /login, /dashboard 접근 |
| 12 | API 엔드포인트 동작 | 주요 API 호출 테스트 |
| 13 | 인증 플로우 | 로그인/로그아웃 정상 |
| 14 | 결제 플로우 (해당 시) | 테스트 결제 성공 |
| 15 | 에러 페이지 | 404, 500 페이지 존재 |

### SEO / 메타데이터 (권장)

| # | 항목 | 검증 방법 |
|---|------|----------|
| 16 | title 태그 | 각 페이지 고유 title |
| 17 | meta description | 120자 이내 설명 |
| 18 | OG 이미지 | 1200x630 이미지 존재 |
| 19 | sitemap.xml | /sitemap.xml 접근 가능 |
| 20 | robots.txt | /robots.txt 접근 가능 |

### 성능 (권장)

| # | 항목 | 검증 방법 |
|---|------|----------|
| 21 | 번들 크기 | 메인 번들 200KB 이하 |
| 22 | 이미지 최적화 | WebP/AVIF 사용 |
| 23 | 폰트 최적화 | next/font 또는 preload |
| 24 | Core Web Vitals | LCP <2.5s, CLS <0.1 |
| 25 | 불필요한 의존성 | 사용 안하는 패키지 제거 |

### 보안 (권장)

| # | 항목 | 검증 방법 |
|---|------|----------|
| 26 | 민감 파일 제외 | .env, credentials 배포 안됨 |
| 27 | CSP 헤더 | Content-Security-Policy 설정 |
| 28 | HTTPS 리다이렉트 | HTTP → HTTPS 자동 전환 |
| 29 | API 인증 | 공개 API에 rate limit |
| 30 | 의존성 취약점 | `npm audit` 심각 이슈 없음 |

---

## 2. 프레임워크별 빌드 검증 명령어

### Next.js

```bash
# 1. 타입 체크
npx tsc --noEmit

# 2. 린트
npx eslint . --no-warn-ignored

# 3. 빌드
npm run build

# 4. 빌드 결과 확인
ls -la .next/
# static/, server/, cache/ 디렉토리 존재해야 함

# 5. 로컬에서 프로덕션 모드 테스트
npm start
# localhost:3000에서 핵심 페이지 확인
```

### Vite

```bash
# 1. 타입 체크
npx tsc --noEmit

# 2. 빌드
npm run build

# 3. 빌드 결과 확인
ls -la dist/
du -sh dist/

# 4. 로컬 프리뷰
npx vite preview
```

### Astro

```bash
# 1. 체크
npx astro check

# 2. 빌드
npm run build

# 3. 프리뷰
npm run preview
```

### SvelteKit

```bash
# 1. 체크
npx svelte-check

# 2. 빌드
npm run build

# 3. 프리뷰
npm run preview
```

---

## 3. 환경변수 완전성 검증

### 검증 스크립트

```bash
#!/bin/bash
# scripts/check-env.sh
# 필요한 환경변수가 모두 설정되었는지 확인

REQUIRED_VARS=(
  "DATABASE_URL"
  "NEXT_PUBLIC_API_URL"
  "NEXT_PUBLIC_SUPABASE_URL"
  "NEXT_PUBLIC_SUPABASE_ANON_KEY"
)

OPTIONAL_VARS=(
  "SENTRY_DSN"
  "ANALYTICS_ID"
  "RESEND_API_KEY"
)

echo "=== Environment Variable Check ==="
MISSING=0

for var in "${REQUIRED_VARS[@]}"; do
  if [ -z "${!var}" ]; then
    echo "  MISSING (required): ${var}"
    MISSING=$((MISSING + 1))
  else
    echo "  OK: ${var}"
  fi
done

for var in "${OPTIONAL_VARS[@]}"; do
  if [ -z "${!var}" ]; then
    echo "  SKIP (optional): ${var}"
  else
    echo "  OK: ${var}"
  fi
done

echo ""
if [ $MISSING -gt 0 ]; then
  echo "FAIL: ${MISSING} required variables missing!"
  exit 1
else
  echo "PASS: All required variables set."
fi
```

### 코드 내 검증 (런타임)

```typescript
// lib/env.ts
const required = [
  'DATABASE_URL',
  'NEXT_PUBLIC_SUPABASE_URL',
  'NEXT_PUBLIC_SUPABASE_ANON_KEY',
] as const;

for (const key of required) {
  if (!process.env[key]) {
    throw new Error(`Missing required environment variable: ${key}`);
  }
}
```

---

## 4. 번들 크기 임계값 확인

### Next.js 번들 분석

```bash
# next.config.js에 분석 도구 추가
# npm install @next/bundle-analyzer

# 분석 실행
ANALYZE=true npm run build
```

### 크기 임계값

| 항목 | 권장 | 경고 | 위험 |
|------|:----:|:----:|:----:|
| First Load JS | <100KB | 100~200KB | >200KB |
| 메인 번들 | <80KB | 80~150KB | >150KB |
| 페이지 번들 | <50KB | 50~100KB | >100KB |
| 전체 빌드 | <5MB | 5~10MB | >10MB |

### 빠른 크기 확인

```bash
# Next.js 빌드 후 크기 요약
npm run build 2>&1 | grep -A 20 "Route (app)"

# dist 폴더 전체 크기
du -sh .next/ 2>/dev/null || du -sh dist/ 2>/dev/null
```

---

## 5. API 엔드포인트 헬스체크

### 로컬 테스트

```bash
# 서버 시작 후
npm run dev &
sleep 5

# 주요 엔드포인트 확인
ENDPOINTS=(
  "http://localhost:3000/"
  "http://localhost:3000/api/health"
  "http://localhost:3000/login"
)

for url in "${ENDPOINTS[@]}"; do
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$url")
  if [ "$STATUS" = "200" ]; then
    echo "OK ($STATUS): $url"
  else
    echo "FAIL ($STATUS): $url"
  fi
done

# 서버 종료
kill %1
```

### 배포 후 검증

```bash
# 배포 URL로 헬스체크
DEPLOY_URL="https://your-deploy.vercel.app"

PAGES=(
  "/"
  "/login"
  "/api/health"
  "/sitemap.xml"
  "/robots.txt"
)

echo "=== Post-Deploy Health Check ==="
for page in "${PAGES[@]}"; do
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" "${DEPLOY_URL}${page}")
  TIMING=$(curl -s -o /dev/null -w "%{time_total}" "${DEPLOY_URL}${page}")
  echo "  ${STATUS} (${TIMING}s): ${page}"
done
```

---

## 6. Quick Deploy 플로우

최소한의 확인으로 빠르게 배포할 때:

```bash
# 1. 빌드 테스트 (필수)
npm run build

# 2. 배포
bash ~/.claude/skills/vercel-deploy-claimable/scripts/deploy.sh

# 3. 배포 URL 헬스체크
curl -s -o /dev/null -w "%{http_code}" [DEPLOY_URL]
```

### Full Deploy 플로우

프로덕션 배포 시:

```bash
# 1. 코드 품질
npx tsc --noEmit && npx eslint . --no-warn-ignored

# 2. 테스트
npm test

# 3. 빌드
npm run build

# 4. 번들 크기 확인
du -sh .next/

# 5. 환경변수 확인
# Vercel Dashboard에서 Production 환경변수 리뷰

# 6. 배포
bash ~/.claude/skills/vercel-deploy-claimable/scripts/deploy.sh

# 7. 헬스체크
# 배포 URL에서 핵심 페이지 확인

# 8. 모니터링
# Sentry/Analytics에서 에러 급증 없는지 확인
```

---

## 7. 배포 실패 대응

| 실패 유형 | 원인 | 즉시 조치 |
|----------|------|----------|
| 빌드 실패 | 코드 에러 | 빌드 로그 확인 → 수정 → 재배포 |
| 런타임 에러 | 환경변수 누락 | Vercel Dashboard에서 환경변수 추가 |
| 504 타임아웃 | 함수 실행 시간 초과 | Serverless Function 최적화 |
| 404 | 라우팅 문제 | vercel.json rewrites 확인 |
| CORS 에러 | 헤더 미설정 | next.config.js headers 추가 |
| 이미지 깨짐 | 경로/도메인 문제 | next.config.js images 설정 |
