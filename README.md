# Vibe Coding Skills

권바이브 - 안티그래비티 X 클로드코드 강의에서 사용하는 Claude Code 스킬 & 에이전트 모음입니다.

## 설치

```bash
git clone https://github.com/eli-kardis/vibe-coding-skills.git
cd vibe-coding-skills
bash install.sh
```

설치 후 Claude Code를 재시작하면 적용됩니다.

> 이미 같은 이름의 스킬/에이전트가 있으면 덮어쓰지 않고 건너뜁니다.

## 포함된 스킬 (26개)

| 카테고리 | 스킬 | 설명 |
|---------|------|------|
| **개발 워크플로우** | `commit` | TypeScript/ESLint 검증 후 안전한 커밋 |
| | `feature-dev` | 탐색 → 설계 → 구현 → 리뷰 → 테스트 체계적 기능 개발 |
| | `test-driven-development` | Red-Green-Refactor TDD 워크플로우 |
| | `systematic-debugging` | 근본 원인 조사를 먼저 강제하는 디버깅 |
| | `ralph` | 작업 완료까지 자기 참조 루프 + 아키텍트 검증 |
| **코드 품질** | `codebase-analyzer` | 코드 리뷰, 버그 탐지, 리팩토링 제안 종합 도구 |
| | `web-design-guidelines` | 100+ 접근성/성능/UX 규칙 기반 UI 감사 |
| **배포 & 인프라** | `deploy-safety-guard` | 기업 배포 5단계 안전장치 점검 |
| | `site-auditor` | 성능 + 디자인 + SEO + 백엔드 종합 점검 |
| | `performance-checker` | 빌드 에러, 번들 크기, 사이트 성능 점검 |
| | `vercel-deploy-claimable` | 인증 없이 Vercel 배포 |
| | `seo-master` | Next.js App Router SEO 최적화 |
| **디자인 & 콘텐츠** | `b2b-landing` | 전환 최적화 B2B SaaS 랜딩 페이지 생성 |
| | `artifacts-builder` | React + Tailwind + shadcn/ui 아티팩트 생성 |
| | `design-master` | AI slop 방지 디자인 시스템 레퍼런스 |
| **브라우저 & 테스트** | `agent-browser` | 헤드리스 브라우저 크롤링/스크래핑 |
| | `webapp-testing` | Playwright 기반 웹앱 테스트 |
| **에이전트 관리** | `orchestrate` | 멀티 에이전트 병렬 실행 오케스트레이션 |
| | `debate` | 에이전트 간 수평 토론 |
| **생성 & 문서** | `start-docs` | PRD, TRD, ERD 등 기획 문서 일괄 생성 |
| | `skill-creator` | 새 스킬 생성 가이드 |
| | `mcp-builder` | MCP 서버 생성 가이드 |
| | `find-skills` | 설치 가능한 스킬 탐색 |
| **Supabase** | `supabase-edge-functions` | Edge Functions 배포/관리 |
| | `supabase-postgres-best-practices` | PostgreSQL 베스트 프랙티스 레퍼런스 |
| | `react-best-practices` | React & Next.js 베스트 프랙티스 레퍼런스 |

## 포함된 에이전트 (14개)

| 카테고리 | 에이전트 | 역할 |
|---------|---------|------|
| **기획 & 전략** | `project-planner` | PRD/TRD/ERD 생성, 스코프 정의 |
| | `product-strategist` | MVP 스코프, 기능 우선순위 |
| | `ux-researcher` | 페르소나, 유저 플로우, 사용성 테스트 |
| **프론트엔드** | `frontend-design-specialist` | 프로덕션급 UI 구현, 접근성 100+ 규칙 |
| | `seo-content-optimizer` | 메타태그, 한국어 B2C 카피, 사이트 감사 |
| **백엔드 & 인프라** | `api-architect` | REST/GraphQL API 설계, 인증 흐름 |
| | `supabase-db-specialist` | 스키마 설계, 쿼리 최적화, RLS 정책 |
| | `devops-engineer` | Docker, CI/CD, IaC |
| | `deploy-safety-checker` | 5단계 인프라 점검, 번들 분석 |
| | `security-specialist` | OWASP Top 10, 보안 취약점 분석 |
| **코드 품질** | `code-reviewer` | 코드 리뷰, 아키텍처 패턴, 기술부채 |
| | `performance-optimizer` | 번들, 렌더링, DB 쿼리, Core Web Vitals |
| | `test-writer` | TDD, 단위/통합/E2E 테스트 작성 |
| **문서** | `technical-writer` | API 문서, README, 체인지로그, DX 최적화 |

## 스킬 vs 에이전트

| | 스킬 (Skill) | 에이전트 (Agent) |
|---|---|---|
| **저장 위치** | `~/.claude/skills/` | `~/.claude/agents/` |
| **호출** | 슬래시 명령어 또는 자연어 | Task 도구로 자동 위임 |
| **실행** | 메인 대화에서 직접 | 별도 서브프로세스에서 병렬 가능 |
| **용도** | 반복 워크플로우 자동화 | 전문 분야별 깊은 분석/작업 |
