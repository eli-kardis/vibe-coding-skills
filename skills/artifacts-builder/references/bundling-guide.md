# Bundling Guide

Claude.ai Artifact 빌드 프로세스, CDN 활용, 의존성 관리, 최적화 전략.

---

## Artifact 빌드 구조

### 빌드 파이프라인

```
소스 파일 (.tsx)
  │
  ├─ React 컴포넌트 → JSX 변환 (Babel CDN)
  ├─ Tailwind CSS → CDN 런타임
  ├─ shadcn/ui → 인라인 컴포넌트
  └─ 외부 라이브러리 → esm.sh / unpkg CDN
  │
  ▼
단일 HTML 파일 (self-contained)
```

### CDN Import 전략

```html
<!-- React 18 -->
<script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>

<!-- Babel (JSX 변환) -->
<script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>

<!-- Tailwind CSS (런타임) -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- 선택적 라이브러리 -->
<!-- Recharts (차트) -->
<script src="https://unpkg.com/recharts@2/umd/Recharts.js"></script>

<!-- Lucide Icons -->
<script src="https://unpkg.com/lucide-react@latest/dist/umd/lucide-react.min.js"></script>

<!-- Framer Motion -->
<script src="https://unpkg.com/framer-motion@11/dist/framer-motion.js"></script>
```

### 버전 고정 규칙

```
Good: 메이저 버전 고정
  react@18
  react-dom@18
  recharts@2
  tailwindcss@3

Bad: 버전 미고정 (프로덕션 불안정)
  react@latest
  recharts@latest

Best: 정확한 버전 (중요 프로젝트)
  react@18.2.0
  recharts@2.12.7
```

---

## 스크립트 활용

### init_artifact.sh

artifacts-builder 스킬의 초기화 스크립트.

```
기능:
  1. 디렉토리 구조 생성
  2. package.json 생성 (React, Tailwind, shadcn/ui)
  3. tsconfig.json 설정
  4. Tailwind 설정
  5. shadcn/ui 초기화
  6. 기본 컴포넌트 생성
```

### bundle_artifact.sh

빌드 및 단일 HTML 번들링.

```
기능:
  1. TypeScript 컴파일
  2. 번들링 (esbuild)
  3. CSS 추출
  4. HTML 템플릿에 인라인
  5. 결과물 크기 검증
```

### preview_artifact.sh

로컬 미리보기 서버.

```
기능:
  1. 빌드 실행
  2. 로컬 서버 시작 (포트 3333)
  3. 브라우저 자동 열기
  4. 파일 감시 (hot reload)
```

---

## 의존성 관리

### 의존성 크기 매트릭스

| 라이브러리 | CDN 크기 | 용도 | 필수 |
|-----------|:--------:|------|:----:|
| React | 42KB | UI 프레임워크 | Yes |
| ReactDOM | 130KB | DOM 렌더링 | Yes |
| Babel | 780KB | JSX 변환 | Yes |
| Tailwind CDN | 360KB | 스타일링 | Yes |
| Recharts | 180KB | 차트 | No |
| Lucide React | 95KB | 아이콘 | No |
| Framer Motion | 140KB | 애니메이션 | No |

### 로딩 전략

```html
<!-- 필수 라이브러리: 동기 로딩 -->
<script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>

<!-- 선택 라이브러리: 조건부 로딩 -->
<script>
  // 차트가 필요한 경우에만 로드
  function loadRecharts() {
    return new Promise((resolve) => {
      const script = document.createElement('script');
      script.src = 'https://unpkg.com/recharts@2/umd/Recharts.js';
      script.onload = resolve;
      document.head.appendChild(script);
    });
  }
</script>
```

### esm.sh 활용

```html
<!-- ES 모듈로 직접 import -->
<script type="module">
  import confetti from 'https://esm.sh/canvas-confetti@1.9.2';
  import { format } from 'https://esm.sh/date-fns@3.3.1';

  // 사용
  confetti();
  console.log(format(new Date(), 'yyyy-MM-dd'));
</script>
```

---

## 최적화 전략

### 번들 크기 최적화

```
목표: 전체 HTML < 2MB (CDN 제외)

전략:
  1. 인라인 코드 최소화
     - 컴포넌트 코드: < 500줄
     - CSS 인라인: < 100줄 (Tailwind CDN 활용)

  2. 이미지 최적화
     - SVG 인라인 (아이콘)
     - 외부 이미지는 URL 참조
     - Base64 인코딩 최소화 (50KB 이하만)

  3. 코드 정리
     - 미사용 컴포넌트 제거
     - 중복 유틸 통합
     - 불필요한 주석 제거
```

### 렌더링 성능

```typescript
// 1. 메모이제이션
const MemoizedList = React.memo(function List({ items }: { items: Item[] }) {
  return (
    <ul>
      {items.map(item => (
        <li key={item.id}>{item.name}</li>
      ))}
    </ul>
  );
});

// 2. 가상화 (긴 목록)
function VirtualList({
  items,
  itemHeight,
  containerHeight,
}: {
  items: any[];
  itemHeight: number;
  containerHeight: number;
}) {
  const [scrollTop, setScrollTop] = React.useState(0);

  const startIndex = Math.floor(scrollTop / itemHeight);
  const endIndex = Math.min(
    startIndex + Math.ceil(containerHeight / itemHeight) + 1,
    items.length
  );

  const visibleItems = items.slice(startIndex, endIndex);
  const totalHeight = items.length * itemHeight;
  const offsetY = startIndex * itemHeight;

  return (
    <div
      style={{ height: containerHeight, overflow: 'auto' }}
      onScroll={(e) => setScrollTop(e.currentTarget.scrollTop)}
    >
      <div style={{ height: totalHeight, position: 'relative' }}>
        <div style={{ transform: `translateY(${offsetY}px)` }}>
          {visibleItems.map((item, i) => (
            <div key={startIndex + i} style={{ height: itemHeight }}>
              {item.name}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

// 3. 디바운스
function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = React.useState(value);

  React.useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}
```

---

## HTML 템플릿

### 기본 템플릿

```html
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Artifact</title>

  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            background: 'hsl(var(--background))',
            foreground: 'hsl(var(--foreground))',
            primary: { DEFAULT: 'hsl(var(--primary))', foreground: 'hsl(var(--primary-foreground))' },
            muted: { DEFAULT: 'hsl(var(--muted))', foreground: 'hsl(var(--muted-foreground))' },
            accent: { DEFAULT: 'hsl(var(--accent))', foreground: 'hsl(var(--accent-foreground))' },
            destructive: { DEFAULT: 'hsl(var(--destructive))' },
            border: 'hsl(var(--border))',
            input: 'hsl(var(--input))',
            ring: 'hsl(var(--ring))',
            card: { DEFAULT: 'hsl(var(--card))', foreground: 'hsl(var(--card-foreground))' },
          },
        },
      },
    };
  </script>

  <style>
    :root {
      --background: 0 0% 100%;
      --foreground: 222.2 84% 4.9%;
      --card: 0 0% 100%;
      --card-foreground: 222.2 84% 4.9%;
      --primary: 222.2 47.4% 11.2%;
      --primary-foreground: 210 40% 98%;
      --muted: 210 40% 96%;
      --muted-foreground: 215.4 16.3% 46.9%;
      --accent: 210 40% 96%;
      --accent-foreground: 222.2 47.4% 11.2%;
      --destructive: 0 84.2% 60.2%;
      --border: 214.3 31.8% 91.4%;
      --input: 214.3 31.8% 91.4%;
      --ring: 222.2 84% 4.9%;
    }

    .dark {
      --background: 222.2 84% 4.9%;
      --foreground: 210 40% 98%;
      --card: 222.2 84% 4.9%;
      --card-foreground: 210 40% 98%;
      --primary: 210 40% 98%;
      --primary-foreground: 222.2 47.4% 11.2%;
      --muted: 217.2 32.6% 17.5%;
      --muted-foreground: 215 20.2% 65.1%;
      --accent: 217.2 32.6% 17.5%;
      --accent-foreground: 210 40% 98%;
      --destructive: 0 62.8% 30.6%;
      --border: 217.2 32.6% 17.5%;
      --input: 217.2 32.6% 17.5%;
      --ring: 212.7 26.8% 83.9%;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: hsl(var(--background));
      color: hsl(var(--foreground));
    }
  </style>

  <!-- React -->
  <script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
</head>
<body>
  <div id="root"></div>

  <script type="text/babel" data-type="module">
    // 컴포넌트 코드 시작

    function App() {
      return (
        <div className="min-h-screen p-8">
          <h1 className="text-3xl font-bold">Hello Artifact</h1>
        </div>
      );
    }

    // 렌더링
    const root = ReactDOM.createRoot(document.getElementById('root'));
    root.render(<App />);
  </script>
</body>
</html>
```

---

## 트러블슈팅

| 문제 | 원인 | 해결 |
|------|------|------|
| Babel 에러 | JSX 문법 오류 | type="text/babel" 확인 |
| Tailwind 클래스 미적용 | CDN 스크립트 순서 | Tailwind script를 React 전에 |
| 다크모드 안됨 | CSS 변수 미설정 | :root, .dark 스타일 확인 |
| CDN 로드 실패 | 네트워크/차단 | unpkg → esm.sh 폴백 |
| 느린 렌더링 | Babel 런타임 변환 | 코드 최소화, 컴포넌트 분리 |
| 이미지 깨짐 | 상대 경로 사용 | 절대 URL 사용 |
| 모바일 레이아웃 깨짐 | viewport 미설정 | meta viewport 추가 |
| 한글 깨짐 | charset 미설정 | meta charset="UTF-8" |

---

## 크기 제한 가이드

```
Claude.ai Artifact 제한:
  - 최대 콘텐츠 크기: ~100KB (코드 영역)
  - CDN은 크기 제한 미포함
  - 인라인 이미지 (Base64): 최소화 권장

권장 크기:
  - 인라인 코드: < 30KB (약 800줄)
  - 인라인 CSS: < 5KB
  - 인라인 SVG: 아이콘당 < 2KB
  - 전체: < 50KB (CDN 제외)

초과 시 전략:
  1. 컴포넌트 코드 축소 (불필요 기능 제거)
  2. 인라인 데이터를 외부 URL로 이동
  3. 복잡한 로직을 간소화
  4. shadcn 컴포넌트 중 사용하는 것만 포함
```

---

## 안티패턴

| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| 모든 라이브러리 CDN 로드 | 초기 로딩 5초+ | 필요한 것만 로드 |
| React dev 빌드 사용 | 성능 저하, 경고 메시지 | production.min.js 사용 |
| CSS-in-JS 인라인 | 번들 크기 증가 | Tailwind 클래스 |
| Base64 이미지 대량 사용 | HTML 크기 폭증 | 외부 URL 참조 |
| 전역 변수 남용 | 충돌, 디버깅 어려움 | React Context 사용 |
| window.onload 대신 DOMContentLoaded | 타이밍 문제 | ReactDOM.createRoot |
