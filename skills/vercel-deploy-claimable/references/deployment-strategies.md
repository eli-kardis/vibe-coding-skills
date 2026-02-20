# Deployment Strategies

프레임워크별 배포 최적화, 환경변수 관리, 모노레포, 롤백 가이드.

---

## 1. 프레임워크별 배포 최적화

### Next.js

```json
// next.config.js 배포 최적화
{
  // 출력 최적화
  "output": "standalone",  // Docker 배포 시
  // 이미지 최적화
  "images": {
    "formats": ["image/avif", "image/webp"],
    "remotePatterns": [
      { "protocol": "https", "hostname": "**.supabase.co" }
    ]
  },
  // 빌드 캐시
  "experimental": {
    "turbotrace": {}
  }
}
```

**Vercel 설정:**
- Framework Preset: `Next.js` (자동 감지)
- Build Command: `next build` (기본)
- Output Directory: `.next` (기본)
- Node.js Version: 20.x

**최적화 체크리스트:**
- [ ] `next.config.js`에 불필요한 redirect/rewrite 최소화
- [ ] 이미지 최적화 설정 (formats, sizes)
- [ ] ISR/SSG 페이지 캐싱 전략 설정
- [ ] 미들웨어 Edge Runtime 확인

### Vite (React/Vue/Svelte)

```javascript
// vite.config.ts 배포 최적화
export default defineConfig({
  build: {
    target: 'es2020',
    minify: 'terser',
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom'],
        },
      },
    },
  },
});
```

**Vercel 설정:**
- Framework Preset: `Vite`
- Build Command: `vite build`
- Output Directory: `dist`

### Astro

```javascript
// astro.config.mjs
import { defineConfig } from 'astro/config';
import vercel from '@astrojs/vercel/serverless';

export default defineConfig({
  output: 'hybrid',  // SSR + SSG 혼합
  adapter: vercel({
    webAnalytics: { enabled: true },
  }),
});
```

**Vercel 설정:**
- Framework Preset: `Astro`
- Output Directory: `dist`

### SvelteKit

```javascript
// svelte.config.js
import adapter from '@sveltejs/adapter-vercel';

export default {
  kit: {
    adapter: adapter({
      runtime: 'edge',  // Edge Functions 사용
    }),
  },
};
```

---

## 2. 환경변수 관리

### Preview vs Production 분리

```
# .env.local (로컬 개발)
NEXT_PUBLIC_API_URL=http://localhost:3000/api
DATABASE_URL=postgresql://localhost:5432/dev

# Vercel Dashboard에서 설정
# Production:
NEXT_PUBLIC_API_URL=https://api.example.com
DATABASE_URL=postgresql://prod-host:5432/prod

# Preview:
NEXT_PUBLIC_API_URL=https://staging-api.example.com
DATABASE_URL=postgresql://staging-host:5432/staging
```

### 환경변수 카테고리

| 카테고리 | 접두사 | 노출 범위 | 예시 |
|----------|--------|----------|------|
| 공개 | `NEXT_PUBLIC_` | 클라이언트 + 서버 | API URL, 앱 이름 |
| 비공개 | 없음 | 서버만 | DB URL, API 키 |
| 빌드타임 | 없음 | 빌드 시만 | Sentry DSN |

### 환경변수 검증 패턴

```typescript
// lib/env.ts
import { z } from 'zod';

const envSchema = z.object({
  DATABASE_URL: z.string().url(),
  NEXT_PUBLIC_API_URL: z.string().url(),
  STRIPE_SECRET_KEY: z.string().startsWith('sk_'),
  RESEND_API_KEY: z.string().min(1),
});

export const env = envSchema.parse(process.env);
```

### 민감 변수 체크

```bash
# 코드에 하드코딩된 시크릿 검색
grep -rn "sk_live\|pk_live\|password\|secret" --include="*.ts" --include="*.tsx" \
  --exclude-dir=node_modules --exclude-dir=.next

# .env 파일이 gitignore에 있는지 확인
grep "\.env" .gitignore
```

---

## 3. 모노레포 배포 전략

### Root Filter

```json
// vercel.json (루트)
{
  "ignoreCommand": "npx turbo-ignore"
}
```

Vercel이 변경된 패키지만 빌드:

```
monorepo/
├── apps/
│   ├── web/          # Vercel 프로젝트 1
│   └── admin/        # Vercel 프로젝트 2
├── packages/
│   ├── ui/
│   └── shared/
├── turbo.json
└── package.json
```

### Turborepo 설정

```json
// turbo.json
{
  "pipeline": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": [".next/**", "dist/**"]
    },
    "lint": {},
    "test": {
      "dependsOn": ["build"]
    }
  }
}
```

### 프로젝트별 Vercel 설정

```bash
# apps/web을 Vercel 프로젝트로 연결
cd apps/web
vercel link

# Root Directory를 Vercel Dashboard에서 설정:
# apps/web
```

### Turbo Prune (빌드 최적화)

```dockerfile
# Docker 배포 시
FROM node:20-alpine AS pruner
RUN npx turbo prune --scope=web --docker

FROM node:20-alpine AS builder
COPY --from=pruner /app/out/json/ .
RUN npm install
COPY --from=pruner /app/out/full/ .
RUN npx turbo run build --filter=web
```

---

## 4. 빌드 캐시 최적화

### Vercel 빌드 캐시

```json
// next.config.js
module.exports = {
  // .next/cache를 Vercel이 자동 캐시
  // 추가 설정 불필요 (Vercel에서 자동 처리)
};
```

### 캐시 무효화가 필요한 경우

```bash
# 강제 재빌드 (캐시 무시)
# Vercel Dashboard > Deployments > Redeploy > "Redeploy with existing Build Cache" 해제
```

### 캐시 효율화

| 전략 | 방법 | 효과 |
|------|------|------|
| 의존성 캐시 | lock 파일 기반 | 빌드 30~50% 단축 |
| 빌드 캐시 | .next/cache 유지 | 증분 빌드 |
| 이미지 캐시 | Vercel Image Optimization | CDN 캐시 |

---

## 5. 롤백 절차

### Vercel Dashboard 롤백

```
1. Vercel Dashboard > 프로젝트 > Deployments
2. 이전 성공한 배포 찾기
3. "..." 메뉴 > "Promote to Production"
4. 확인
```

### CLI 롤백

```bash
# 배포 목록 확인
vercel ls

# 특정 배포를 프로덕션으로 승격
vercel promote [deployment-url]
```

### Instant Rollback

Vercel은 이전 배포를 그대로 유지하므로 롤백이 즉시 가능:
- 빌드 불필요 (이전 빌드 결과물 재사용)
- DNS 전환만 발생 (수 초 내)

### 롤백 체크리스트

- [ ] 롤백 대상 배포가 정상 동작했는지 확인
- [ ] DB 마이그레이션이 있었다면 역방향 호환 확인
- [ ] 환경변수 변경이 있었다면 이전 값 확인
- [ ] 롤백 후 핵심 기능 스모크 테스트

---

## 6. 커스텀 도메인 + SSL

### 도메인 연결

```bash
# Vercel Dashboard > Settings > Domains
# 또는 CLI
vercel domains add example.com
```

### DNS 설정

| 레코드 타입 | 이름 | 값 |
|------------|------|-----|
| A | @ | 76.76.21.21 |
| CNAME | www | cname.vercel-dns.com |

### SSL 자동 설정

Vercel이 Let's Encrypt SSL을 자동 프로비저닝:
- 도메인 추가 시 자동 발급
- 만료 전 자동 갱신
- HTTP → HTTPS 리다이렉트 기본 활성화

### 멀티 도메인

```
# 한 프로젝트에 여러 도메인
example.com          → 메인 도메인
www.example.com      → 메인으로 리다이렉트
app.example.com      → 동일 프로젝트 (미들웨어로 분기)
```

---

## 7. 배포 안티패턴

| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| node_modules 포함 배포 | 번들 거대화 | .vercelignore에 추가 |
| 환경변수 하드코딩 | 보안 위험, 환경 분리 불가 | Vercel Dashboard에서 관리 |
| 빌드 에러 무시 배포 | 프로덕션 장애 | CI에서 빌드 검증 필수 |
| DB 마이그레이션과 동시 배포 | 롤백 불가 | 마이그레이션 먼저, 배포 후 |
| Preview 없이 바로 Production | 검증 부재 | PR마다 Preview 배포 |
| 모든 환경변수 동일 | 개발/프로덕션 혼재 | 환경별 분리 |

### Before/After

```bash
# Bad: 환경변수를 코드에 직접
const API_URL = "https://api.production.com"

# Good: 환경변수 사용
const API_URL = process.env.NEXT_PUBLIC_API_URL
```

```json
// Bad: vercelignore 없이 모든 파일 포함
// 배포 크기: 500MB+

// Good: .vercelignore
// node_modules
// .git
// tests/
// docs/
// *.test.ts
// 배포 크기: 50MB
```
