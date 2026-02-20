# Architecture Patterns

feature-dev 워크플로우에서 사용하는 아키텍처 설계 패턴, 기술 의사결정 프레임워크, 구현 전략.

---

## 아키텍처 설계 프로세스

### 설계 전 탐색 체크리스트

```
1. 기존 코드 탐색
   □ 유사 기능 구현 존재 여부
   □ 사용 중인 패턴/컨벤션 파악
   □ 공유 유틸/컴포넌트 파악
   □ 테스트 패턴 파악

2. 제약 조건 확인
   □ 프레임워크 버전 (Next.js 14/15, React 18/19)
   □ 상태 관리 (Zustand, Jotai, Context)
   □ 스타일링 (Tailwind, CSS Modules, styled-components)
   □ DB/API (Supabase, Prisma, tRPC)

3. 비기능 요구사항
   □ 성능 목표 (LCP, FCP, TTFB)
   □ 접근성 요건 (WCAG 레벨)
   □ SEO 요구 (SSR/SSG 필요 여부)
   □ 보안 요건 (인증, 권한)
```

### 설계 의사결정 기록 (ADR)

```markdown
## ADR: [기능명] 아키텍처 결정

### 맥락
[왜 이 기능이 필요한가, 어떤 문제를 해결하는가]

### 검토한 옵션
1. **옵션 A**: [설명] - 장점/단점
2. **옵션 B**: [설명] - 장점/단점
3. **옵션 C**: [설명] - 장점/단점

### 결정
[선택한 옵션 + 이유]

### 영향
- 수정 파일: [목록]
- 새 파일: [목록]
- 마이그레이션: [필요 여부]
- 테스트: [전략]
```

---

## Next.js App Router 패턴

### 라우트 구조 설계

```
기능별 디렉토리 구조:

app/
├── (public)/              # 비인증 레이아웃 그룹
│   ├── layout.tsx         # 공개 레이아웃
│   ├── page.tsx           # 랜딩
│   ├── pricing/page.tsx   # 가격
│   └── blog/
│       ├── page.tsx       # 목록
│       └── [slug]/page.tsx # 상세
├── (auth)/                # 인증 레이아웃 그룹
│   ├── layout.tsx         # 인증 레이아웃 (사이드바, 헤더)
│   ├── dashboard/page.tsx
│   ├── settings/
│   │   ├── page.tsx       # 일반 설정
│   │   ├── profile/page.tsx
│   │   └── billing/page.tsx
│   └── projects/
│       ├── page.tsx       # 프로젝트 목록
│       └── [id]/
│           ├── page.tsx   # 프로젝트 상세
│           ├── settings/page.tsx
│           └── members/page.tsx
├── api/
│   ├── webhooks/
│   │   └── stripe/route.ts
│   └── [...catchall]/route.ts  # API 폴백
└── (admin)/               # 관리자 그룹
    ├── layout.tsx         # 관리자 전용 레이아웃
    └── admin/
        └── page.tsx
```

### Server Component vs Client Component 결정

```
Server Component (기본):
  ✓ 데이터 fetch
  ✓ DB 직접 접근
  ✓ 환경변수 사용 (서버 전용)
  ✓ 큰 의존성 (서버에서만 실행)
  ✓ SEO가 중요한 콘텐츠

Client Component ('use client'):
  ✓ 이벤트 핸들러 (onClick, onChange)
  ✓ useState, useEffect 등 훅
  ✓ 브라우저 API (localStorage, window)
  ✓ 실시간 상호작용 (폼, 모달, 드롭다운)
  ✓ 서드파티 클라이언트 라이브러리

하이브리드 패턴:
  Server Component가 데이터를 fetch
  → Client Component에 props로 전달
  → Client Component가 인터랙션 처리
```

```typescript
// 하이브리드 패턴 예시

// app/projects/page.tsx (Server Component)
import { ProjectList } from './project-list';

export default async function ProjectsPage() {
  const projects = await fetchProjects();  // 서버에서 데이터 fetch

  return (
    <main>
      <h1>프로젝트</h1>
      <ProjectList initialData={projects} />  {/* 클라이언트에 전달 */}
    </main>
  );
}

// app/projects/project-list.tsx (Client Component)
'use client';

import { useState } from 'react';

interface Props {
  initialData: Project[];
}

export function ProjectList({ initialData }: Props) {
  const [filter, setFilter] = useState('');
  const filtered = initialData.filter(p =>
    p.name.toLowerCase().includes(filter.toLowerCase())
  );

  return (
    <div>
      <input
        value={filter}
        onChange={(e) => setFilter(e.target.value)}
        placeholder="프로젝트 검색..."
      />
      <ul>
        {filtered.map(p => (
          <li key={p.id}>{p.name}</li>
        ))}
      </ul>
    </div>
  );
}
```

### 데이터 페칭 패턴

```typescript
// Pattern 1: 병렬 데이터 fetch
// app/dashboard/page.tsx
export default async function DashboardPage() {
  // Bad: 순차 fetch (폭포수)
  // const user = await fetchUser();
  // const projects = await fetchProjects();
  // const stats = await fetchStats();

  // Good: 병렬 fetch
  const [user, projects, stats] = await Promise.all([
    fetchUser(),
    fetchProjects(),
    fetchStats(),
  ]);

  return <Dashboard user={user} projects={projects} stats={stats} />;
}

// Pattern 2: Suspense로 스트리밍
// app/dashboard/page.tsx
import { Suspense } from 'react';

export default async function DashboardPage() {
  const user = await fetchUser(); // 빠른 데이터는 즉시

  return (
    <main>
      <Header user={user} />
      <Suspense fallback={<ProjectsSkeleton />}>
        <ProjectsSection />  {/* 느린 데이터는 스트리밍 */}
      </Suspense>
      <Suspense fallback={<StatsSkeleton />}>
        <StatsSection />
      </Suspense>
    </main>
  );
}

// Pattern 3: Server Action으로 mutation
// app/projects/actions.ts
'use server';

import { revalidatePath } from 'next/cache';

export async function createProject(formData: FormData) {
  const name = formData.get('name') as string;

  const { error } = await supabase
    .from('projects')
    .insert({ name });

  if (error) {
    return { error: error.message };
  }

  revalidatePath('/projects');
  return { success: true };
}
```

---

## 상태 관리 전략

### 상태 유형별 관리 방법

```
| 상태 유형 | 도구 | 예시 |
|----------|------|------|
| 서버 상태 | React Query / SWR | API 데이터, 캐시 |
| UI 상태 | useState | 모달 열림, 탭 선택 |
| 폼 상태 | react-hook-form | 입력값, 검증 에러 |
| 전역 상태 | Zustand / Jotai | 테마, 사용자 설정 |
| URL 상태 | nuqs / searchParams | 필터, 정렬, 페이지 |
| 서버 상태 | Server Component | 초기 데이터 로딩 |
```

### Zustand 패턴

```typescript
// stores/use-project-store.ts
import { create } from 'zustand';

interface ProjectState {
  selectedProjectId: string | null;
  sidebarOpen: boolean;
  actions: {
    selectProject: (id: string) => void;
    toggleSidebar: () => void;
  };
}

export const useProjectStore = create<ProjectState>((set) => ({
  selectedProjectId: null,
  sidebarOpen: true,
  actions: {
    selectProject: (id) => set({ selectedProjectId: id }),
    toggleSidebar: () => set((s) => ({ sidebarOpen: !s.sidebarOpen })),
  },
}));

// 사용 시 actions만 따로 구독 (리렌더 최소화)
const { selectProject, toggleSidebar } = useProjectStore(s => s.actions);
const selectedId = useProjectStore(s => s.selectedProjectId);
```

### URL 상태 패턴

```typescript
// 필터/정렬을 URL에 반영 (공유 가능, 뒤로가기 지원)
// app/projects/page.tsx

interface SearchParams {
  q?: string;
  sort?: 'name' | 'date' | 'status';
  page?: string;
}

export default async function ProjectsPage({
  searchParams,
}: {
  searchParams: Promise<SearchParams>;
}) {
  const params = await searchParams;
  const query = params.q ?? '';
  const sort = params.sort ?? 'date';
  const page = parseInt(params.page ?? '1');

  const projects = await fetchProjects({ query, sort, page });

  return <ProjectList projects={projects} />;
}
```

---

## 컴포넌트 설계 패턴

### Compound Component

```typescript
// 관련 컴포넌트를 네임스페이스로 묶기
// components/card.tsx

interface CardProps {
  children: React.ReactNode;
  className?: string;
}

function CardRoot({ children, className }: CardProps) {
  return <div className={cn('rounded-lg border p-4', className)}>{children}</div>;
}

function CardHeader({ children, className }: CardProps) {
  return <div className={cn('mb-3 border-b pb-3', className)}>{children}</div>;
}

function CardBody({ children, className }: CardProps) {
  return <div className={cn('space-y-2', className)}>{children}</div>;
}

function CardFooter({ children, className }: CardProps) {
  return <div className={cn('mt-3 border-t pt-3 flex justify-end gap-2', className)}>{children}</div>;
}

export const Card = Object.assign(CardRoot, {
  Header: CardHeader,
  Body: CardBody,
  Footer: CardFooter,
});

// 사용
<Card>
  <Card.Header>프로젝트 정보</Card.Header>
  <Card.Body>
    <p>프로젝트 설명...</p>
  </Card.Body>
  <Card.Footer>
    <button>수정</button>
    <button>삭제</button>
  </Card.Footer>
</Card>
```

### Render Props / Children as Function

```typescript
// 데이터 로딩 패턴 추상화
interface AsyncProps<T> {
  promise: Promise<T>;
  loading: React.ReactNode;
  error?: (err: Error) => React.ReactNode;
  children: (data: T) => React.ReactNode;
}

async function Async<T>({ promise, loading, error, children }: AsyncProps<T>) {
  try {
    const data = await promise;
    return <>{children(data)}</>;
  } catch (err) {
    if (error && err instanceof Error) {
      return <>{error(err)}</>;
    }
    return <>{loading}</>;
  }
}
```

---

## API 설계 패턴

### Route Handler 구조

```typescript
// app/api/projects/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { z } from 'zod';
import { createServerClient } from '@/lib/supabase-server';

const CreateProjectSchema = z.object({
  name: z.string().min(1).max(100),
  description: z.string().max(500).optional(),
});

export async function GET(request: NextRequest) {
  const supabase = await createServerClient();
  const { data: { user } } = await supabase.auth.getUser();

  if (!user) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  const { searchParams } = request.nextUrl;
  const page = parseInt(searchParams.get('page') ?? '1');
  const limit = Math.min(parseInt(searchParams.get('limit') ?? '20'), 100);
  const offset = (page - 1) * limit;

  const { data, count } = await supabase
    .from('projects')
    .select('*', { count: 'exact' })
    .eq('user_id', user.id)
    .range(offset, offset + limit - 1)
    .order('created_at', { ascending: false });

  return NextResponse.json({
    data,
    pagination: {
      page,
      limit,
      total: count ?? 0,
      totalPages: Math.ceil((count ?? 0) / limit),
    },
  });
}

export async function POST(request: NextRequest) {
  const supabase = await createServerClient();
  const { data: { user } } = await supabase.auth.getUser();

  if (!user) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  const body = await request.json();
  const parsed = CreateProjectSchema.safeParse(body);

  if (!parsed.success) {
    return NextResponse.json(
      { error: 'Validation failed', details: parsed.error.flatten() },
      { status: 400 },
    );
  }

  const { data, error } = await supabase
    .from('projects')
    .insert({ ...parsed.data, user_id: user.id })
    .select()
    .single();

  if (error) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }

  return NextResponse.json({ data }, { status: 201 });
}
```

### 에러 핸들링 레이어

```typescript
// lib/api-handler.ts
type Handler = (
  req: NextRequest,
  ctx: { user: User; params?: Record<string, string> }
) => Promise<NextResponse>;

export function withAuth(handler: Handler) {
  return async (req: NextRequest, context?: { params: Promise<Record<string, string>> }) => {
    const supabase = await createServerClient();
    const { data: { user }, error } = await supabase.auth.getUser();

    if (error || !user) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    try {
      const params = context?.params ? await context.params : undefined;
      return await handler(req, { user, params });
    } catch (err) {
      console.error('API Error:', err);
      return NextResponse.json(
        { error: 'Internal server error' },
        { status: 500 },
      );
    }
  };
}

// 사용
export const GET = withAuth(async (req, { user }) => {
  // user는 이미 인증된 상태
  const data = await fetchUserData(user.id);
  return NextResponse.json({ data });
});
```

---

## 파일 구조 컨벤션

### Feature-based 구조

```
src/
├── features/
│   ├── auth/
│   │   ├── components/
│   │   │   ├── login-form.tsx
│   │   │   └── signup-form.tsx
│   │   ├── hooks/
│   │   │   └── use-auth.ts
│   │   ├── actions/
│   │   │   └── auth-actions.ts
│   │   ├── lib/
│   │   │   └── auth-utils.ts
│   │   └── types.ts
│   ├── projects/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── actions/
│   │   └── types.ts
│   └── billing/
│       ├── components/
│       ├── hooks/
│       └── types.ts
├── components/        # 공유 UI 컴포넌트
│   ├── ui/           # shadcn/ui
│   └── shared/       # 커스텀 공유
├── lib/              # 유틸리티
├── hooks/            # 공유 훅
└── types/            # 공유 타입
```

### 네이밍 컨벤션

```
파일: kebab-case
  user-profile.tsx, create-project-form.tsx

컴포넌트: PascalCase
  UserProfile, CreateProjectForm

훅: camelCase (use 접두사)
  useAuth, useProjectList

Server Action: camelCase
  createProject, updateSettings

타입: PascalCase
  ProjectResponse, UserRole

상수: SCREAMING_SNAKE_CASE
  MAX_FILE_SIZE, API_BASE_URL
```

---

## 트러블슈팅

| 문제 | 원인 | 해결 |
|------|------|------|
| 빌드 시 hydration 에러 | SC와 CC 경계 불일치 | 'use client' 위치 확인 |
| 서버 컴포넌트에서 훅 사용 | SC에 useState 등 사용 | CC로 분리 |
| 무한 리렌더링 | useEffect 의존성 배열 | 의존성 최소화, useMemo |
| API 호출 중복 | 컴포넌트 트리 중복 fetch | React.cache() 또는 SWR |
| 빌드 크기 증가 | 불필요한 클라이언트 번들 | dynamic import, 트리쉐이킹 |
| 타입 에러 | searchParams 비동기 변경 | Next.js 15: Promise로 await |
| 환경변수 미인식 | 클라이언트에서 서버 변수 | NEXT_PUBLIC_ 접두사 확인 |
| 캐시 갱신 안됨 | revalidate 미호출 | revalidatePath/Tag 확인 |

---

## 안티패턴

```
1. 신 컴포넌트 (God Component)
   문제: 500줄 이상의 컴포넌트, 모든 로직 포함
   해결: Feature 단위로 분리, 최대 200줄

2. Prop Drilling
   문제: 5단계 이상 props 전달
   해결: Zustand/Context, Compound Component

3. 과도한 추상화
   문제: 한 번만 쓰는 유틸/훅 생성
   해결: "3번 반복 시 추상화" 규칙

4. 서버 로직의 클라이언트 유출
   문제: API 키가 클라이언트에 노출
   해결: Server Action, Route Handler 사용

5. 테스트 없는 구현
   문제: 빠른 구현 후 테스트 스킵
   해결: TDD 워크플로우 강제 (Red-Green-Refactor)
```
