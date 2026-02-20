# 번들 최적화 심화 가이드

번들 크기를 줄여 로딩 성능(LCP)과 상호작용성(INP)을 개선하는 전략

---

## 1. 번들 구성 분석

### @next/bundle-analyzer 설정

```bash
npm install @next/bundle-analyzer
```

```javascript
// next.config.js
const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
});

module.exports = withBundleAnalyzer({
  // 기존 설정...
});
```

```json
// package.json
{
  "scripts": {
    "analyze": "ANALYZE=true npm run build"
  }
}
```

```bash
npm run analyze
# 브라우저에서 번들 시각화 리포트 확인
```

---

## 2. Tree Shaking (트리 쉐이킹)

사용하지 않는 코드를 빌드 과정에서 제거

### DO: Named Import 사용
```typescript
// 필요한 함수만 명시적으로 가져오기
import { format, parseISO } from 'date-fns';
```

### DON'T: 전체 모듈 가져오기
```typescript
// 라이브러리 전체를 가져오면 트리쉐이킹 불가
import * as dateFns from 'date-fns'; // ❌
import _ from 'lodash'; // ❌ (lodash-es 사용 권장)
```

### 트리쉐이킹 친화적 라이브러리
| 기존 | 대안 |
|------|------|
| `lodash` | `lodash-es` 또는 개별 import |
| `moment` | `day.js` (2KB vs 67KB) |
| `axios` | `fetch` API (내장) |

---

## 3. Code Splitting (코드 분할)

거대한 번들을 작은 청크로 분할하여 초기 로딩 시간 단축

### React.lazy + Suspense
```tsx
import React, { Suspense, lazy } from 'react';

// 별도 청크로 분리됨
const HeavyComponent = lazy(() => import('./HeavyComponent'));

function MyPage() {
  return (
    <div>
      <h1>My Page</h1>
      <Suspense fallback={<div>Loading...</div>}>
        <HeavyComponent />
      </Suspense>
    </div>
  );
}
```

### next/dynamic (Next.js)
```tsx
import dynamic from 'next/dynamic';

// 클라이언트에서만 로드
const DynamicMap = dynamic(() => import('../components/Map'), {
  loading: () => <p>Loading map...</p>,
  ssr: false
});

// 조건부 로딩
const AdminPanel = dynamic(() => import('../components/AdminPanel'), {
  loading: () => <p>Loading...</p>,
});

function Page({ isAdmin }) {
  return (
    <div>
      <h1>Dashboard</h1>
      {isAdmin && <AdminPanel />}
    </div>
  );
}
```

### 청크 분할 기준
- **페이지별**: Next.js 자동 처리
- **기능별**: 모달, 차트, 에디터 등 무거운 컴포넌트
- **조건별**: 어드민 전용, 프리미엄 기능 등

---

## 4. 의존성 관리

### 정기적인 감사
```bash
# 미사용 의존성 찾기
npx depcheck

# 번들에 포함된 패키지 크기 확인
npx bundle-phobia <package-name>

# 또는 bundlephobia.com에서 확인
```

### 가벼운 대안 교체 예시

| 무거운 라이브러리 | 가벼운 대안 | 크기 비교 |
|------------------|------------|----------|
| moment.js | day.js | 67KB → 2KB |
| lodash | lodash-es | 71KB → 필요한 것만 |
| axios | ky, fetch | 13KB → 0KB |
| uuid | nanoid | 11KB → 1KB |

---

## 5. 서드파티 스크립트 최적화

### next/script로 로딩 시점 제어
```tsx
import Script from 'next/script';

// 페이지 인터랙티브 후 로드
<Script
  src="https://example.com/analytics.js"
  strategy="lazyOnload"
/>

// 웹 워커에서 실행 (실험적)
<Script
  src="https://example.com/heavy-script.js"
  strategy="worker"
/>
```

### 전략 옵션
| strategy | 설명 |
|----------|------|
| `beforeInteractive` | 하이드레이션 전 (거의 사용 안 함) |
| `afterInteractive` | 페이지 인터랙티브 직후 (기본값) |
| `lazyOnload` | 모든 리소스 로드 후 |
| `worker` | 웹 워커에서 실행 (메인 스레드 보호) |

---

## 6. 빌드 최적화 설정

### Next.js 최적화 옵션
```javascript
// next.config.js
module.exports = {
  // SWC 미니파이어 (기본 활성화)
  swcMinify: true,

  // 실험적 기능
  experimental: {
    // 서버 컴포넌트 번들 최적화
    optimizePackageImports: ['@heroicons/react', 'lucide-react'],
  },

  // 모듈 별칭으로 가벼운 버전 사용
  webpack: (config) => {
    config.resolve.alias = {
      ...config.resolve.alias,
      'lodash': 'lodash-es',
    };
    return config;
  },
};
```

---

## 7. 번들 크기 목표

| 항목 | 목표 | 확인 명령어 |
|------|------|------------|
| 메인 번들 | < 200KB (gzip) | `du -sh .next/static/chunks/` |
| First Load JS | < 100KB | Lighthouse 또는 빌드 출력 확인 |
| 개별 청크 | < 100KB | bundle-analyzer |

```bash
# 번들 크기 확인
du -sh .next/static/chunks/

# 빌드 출력에서 First Load JS 확인
npm run build
# Route (app)                              Size     First Load JS
# ─────────────────────────────────────────────────────────────
# ○ /                                     5.2 kB         89 kB
```
