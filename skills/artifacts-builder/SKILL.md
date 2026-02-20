---
name: artifacts-builder
description: Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or shadcn/ui components - not for simple single-file HTML/JSX artifacts.
license: Complete terms in LICENSE.txt
---

# Artifacts Builder

To build powerful frontend claude.ai artifacts, follow these steps:
1. Initialize the frontend repo using `scripts/init-artifact.sh`
2. Develop your artifact by editing the generated code
3. Bundle all code into a single HTML file using `scripts/bundle-artifact.sh`
4. Display artifact to user
5. (Optional) Test the artifact

**Stack**: React 18 + TypeScript + Vite + Parcel (bundling) + Tailwind CSS + shadcn/ui

## Design & Style Guidelines

VERY IMPORTANT: To avoid what is often referred to as "AI slop", avoid using excessive centered layouts, purple gradients, uniform rounded corners, and Inter font.

## Quick Start

### Step 1: Initialize Project

Run the initialization script to create a new React project:
```bash
bash scripts/init-artifact.sh <project-name>
cd <project-name>
```

This creates a fully configured project with:
- ✅ React + TypeScript (via Vite)
- ✅ Tailwind CSS 3.4.1 with shadcn/ui theming system
- ✅ Path aliases (`@/`) configured
- ✅ 40+ shadcn/ui components pre-installed
- ✅ All Radix UI dependencies included
- ✅ Parcel configured for bundling (via .parcelrc)
- ✅ Node 18+ compatibility (auto-detects and pins Vite version)

### Step 2: Develop Your Artifact

To build the artifact, edit the generated files. See **Common Development Tasks** below for guidance.

### Step 3: Bundle to Single HTML File

To bundle the React app into a single HTML artifact:
```bash
bash scripts/bundle-artifact.sh
```

This creates `bundle.html` - a self-contained artifact with all JavaScript, CSS, and dependencies inlined. This file can be directly shared in Claude conversations as an artifact.

**Requirements**: Your project must have an `index.html` in the root directory.

**What the script does**:
- Installs bundling dependencies (parcel, @parcel/config-default, parcel-resolver-tspaths, html-inline)
- Creates `.parcelrc` config with path alias support
- Builds with Parcel (no source maps)
- Inlines all assets into single HTML using html-inline

### Step 4: Share Artifact with User

Finally, share the bundled HTML file in conversation with the user so they can view it as an artifact.

### Step 5: Testing/Visualizing the Artifact (Optional)

Note: This is a completely optional step. Only perform if necessary or requested.

To test/visualize the artifact, use available tools (including other Skills or built-in tools like Playwright or Puppeteer). In general, avoid testing the artifact upfront as it adds latency between the request and when the finished artifact can be seen. Test later, after presenting the artifact, if requested or if issues arise.

## Reference

- **shadcn/ui components**: https://ui.shadcn.com/docs/components

---

## Troubleshooting

| 문제 | 원인 | 해결 |
|------|------|------|
| Babel 변환 에러 | JSX 문법 오류 | type="text/babel" 확인 |
| Tailwind 클래스 미적용 | CDN 스크립트 순서 | Tailwind script를 React 전에 로드 |
| 다크모드 안됨 | CSS 변수 미설정 | :root, .dark 스타일 확인 |
| CDN 로드 실패 | 네트워크 차단 | unpkg → esm.sh 폴백 |
| 콘텐츠 크기 초과 | 인라인 코드 과다 | 컴포넌트 축소, 외부 URL 참조 |
| 한글 깨짐 | charset 미설정 | meta charset="UTF-8" 추가 |

## Anti-patterns

| 패턴 | 문제 | 대안 |
|------|------|------|
| 모든 라이브러리 CDN 로드 | 초기 로딩 5초+ | 필요한 것만 로드 |
| React dev 빌드 사용 | 성능 저하, 경고 메시지 | production.min.js 사용 |
| Base64 이미지 대량 사용 | HTML 크기 폭증 | 외부 URL 참조 |
| 접근성 무시 | 키보드/스크린리더 미지원 | role, aria-*, label 추가 |
| 인라인 스타일 남발 | 다크모드 깨짐 | Tailwind CSS 클래스 |

## References (심화)

| 문서 | 경로 | 내용 |
|------|------|------|
| 컴포넌트 패턴 | `references/component-patterns.md` | shadcn/ui 임베딩, 상태 관리, 레이아웃 |
| 번들링 가이드 | `references/bundling-guide.md` | CDN 전략, 최적화, HTML 템플릿 |