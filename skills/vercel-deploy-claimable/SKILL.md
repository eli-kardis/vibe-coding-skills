---
name: vercel-deploy-claimable
description: Deploy applications and websites to Vercel. Use this skill when the user requests deployment actions such as "Deploy my app", "Deploy this to production", "Create a preview deployment", "Deploy and give me the link", or "Push this live". No authentication required - returns preview URL and claimable deployment link.
metadata:
  author: vercel
  version: "1.0.0"
---

# Vercel Deploy

Deploy any project to Vercel instantly. No authentication required.

## How It Works

1. Packages your project into a tarball (excludes `node_modules` and `.git`)
2. Auto-detects framework from `package.json`
3. Uploads to deployment service
4. Returns **Preview URL** (live site) and **Claim URL** (transfer to your Vercel account)

## Usage

```bash
bash ~/.claude/skills/vercel-deploy-claimable/scripts/deploy.sh [path]
```

**Arguments:**
- `path` - Directory to deploy, or a `.tgz` file (defaults to current directory)

**Examples:**

```bash
# Deploy current directory
bash ~/.claude/skills/vercel-deploy-claimable/scripts/deploy.sh

# Deploy specific project
bash ~/.claude/skills/vercel-deploy-claimable/scripts/deploy.sh /path/to/project

# Deploy existing tarball
bash ~/.claude/skills/vercel-deploy-claimable/scripts/deploy.sh /path/to/project.tgz
```

## Output

```
Preparing deployment...
Detected framework: nextjs
Creating deployment package...
Deploying...
✓ Deployment successful!

Preview URL: https://skill-deploy-abc123.vercel.app
Claim URL:   https://vercel.com/claim-deployment?code=...
```

The script also outputs JSON to stdout for programmatic use:

```json
{
  "previewUrl": "https://skill-deploy-abc123.vercel.app",
  "claimUrl": "https://vercel.com/claim-deployment?code=...",
  "deploymentId": "dpl_...",
  "projectId": "prj_..."
}
```

## Framework Detection

The script auto-detects frameworks from `package.json`. Supported frameworks include:

- **React**: Next.js, Gatsby, Create React App, Remix, React Router
- **Vue**: Nuxt, Vitepress, Vuepress, Gridsome
- **Svelte**: SvelteKit, Svelte, Sapper
- **Other Frontend**: Astro, Solid Start, Angular, Ember, Preact, Docusaurus
- **Backend**: Express, Hono, Fastify, NestJS, Elysia, h3, Nitro
- **Build Tools**: Vite, Parcel
- **And more**: Blitz, Hydrogen, RedwoodJS, Storybook, Sanity, etc.

For static HTML projects (no `package.json`), framework is set to `null`.

## Static HTML Projects

For projects without a `package.json`:
- If there's a single `.html` file not named `index.html`, it gets renamed automatically
- This ensures the page is served at the root URL (`/`)

## Present Results to User

Always show both URLs:

```
✓ Deployment successful!

Preview URL: https://skill-deploy-abc123.vercel.app
Claim URL:   https://vercel.com/claim-deployment?code=...

View your site at the Preview URL.
To transfer this deployment to your Vercel account, visit the Claim URL.
```

## Troubleshooting

### Network Egress Error
If deployment fails due to network restrictions (common on claude.ai), tell the user:
```
1. Go to https://claude.ai/settings/capabilities
2. Add *.vercel.com to the allowed domains
3. Try deploying again
```

### 빌드 실패 (Build Error)
- **원인:** TypeScript 에러, 의존성 미설치, 환경변수 누락
- **해결:** `npm run build` 로컬 실행하여 에러 확인. 에러 수정 후 재배포

### 프레임워크 미감지
- **원인:** package.json 없음, 또는 프레임워크 의존성 미포함
- **해결:** package.json에 프레임워크 의존성 확인. 정적 HTML은 자동으로 `null` 프레임워크 처리

### 환경변수 누락 (런타임 에러)
- **원인:** 빌드 시 필요한 환경변수가 Vercel에 미설정
- **해결:** deploy.sh는 인증 없는 배포이므로 빌드타임 환경변수 제한적. 클라이언트 사이드 변수만 사용 가능

### 배포 URL 접근 불가 (404)
- **원인:** 빌드 출력 디렉토리 불일치, SPA 라우팅 미설정
- **해결:** 프레임워크별 출력 디렉토리 확인 (.next, dist, build). SPA는 vercel.json에 rewrites 추가

### 파일 크기 초과
- **원인:** node_modules, .git, 대용량 에셋 포함
- **해결:** deploy.sh는 자동으로 node_modules와 .git 제외. 추가 제외 필요 시 .vercelignore 사용

### 배포 타임아웃
- **원인:** 빌드 시간 초과 (무료 플랜 45초)
- **해결:** 빌드 최적화. 불필요한 빌드 단계 제거. 의존성 수 최소화

### Claim URL 만료
- **원인:** 일정 기간 후 Claim URL 비활성화
- **해결:** 배포 후 가능한 빨리 Claim URL로 Vercel 계정에 이전

---

## Anti-patterns

| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| node_modules 포함 배포 | 거대한 번들, 느린 배포 | .vercelignore에 추가 (기본 제외됨) |
| 환경변수 하드코딩 | 보안 위험, 환경 분리 불가 | process.env 사용 |
| 빌드 검증 없이 배포 | 런타임 에러 | `npm run build` 먼저 실행 |
| 테스트 없이 배포 | 프로덕션 장애 | 최소 빌드+타입체크 후 배포 |
| 배포 결과 미확인 | 장애 인지 늦음 | 배포 URL 헬스체크 필수 |

---

## References

- `references/deployment-strategies.md` - 프레임워크별 최적화, 환경변수 관리, 모노레포, 롤백
- `references/pre-deploy-checklist.md` - 배포 전 30항목 체크리스트, 번들 크기 확인
