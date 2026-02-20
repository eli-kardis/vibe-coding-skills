# Core Web Vitals 심층 가이드

사용자 경험의 핵심 지표인 LCP, INP, CLS를 이해하고 최적화하는 방법

---

## LCP (Largest Contentful Paint)

뷰포트 내 가장 큰 콘텐츠가 렌더링되는 시간. **2.5초 이하**가 목표.

### 주요 저하 원인
- 느린 서버 응답 시간 (TTFB)
- 렌더링 차단 CSS/JS
- 최적화되지 않은 이미지
- 클라이언트 사이드 렌더링

### DO
```tsx
// LCP 이미지에 우선순위 부여
<img
  src="/hero.jpg"
  fetchpriority="high"
  width={1200}
  height={600}
/>

// 또는 preload 사용
<link rel="preload" href="/hero.jpg" as="image" />
```

### DON'T
```tsx
// LCP 이미지에 lazy loading 금지
<img src="/hero.jpg" loading="lazy" /> // ❌
```

### TTFB 최적화 (200ms 목표)
- **Edge Computing**: Vercel Edge Functions, Cloudflare Workers
- **다계층 캐싱**: 브라우저 → CDN → 오리진
- **Streaming SSR**: 준비된 부분부터 점진적 전송

---

## INP (Interaction to Next Paint)

사용자 상호작용 후 다음 프레임까지의 시간. **200ms 이하**가 목표.

### 주요 저하 원인
- Long Tasks (50ms 이상 메인 스레드 점유)
- 과도한 JavaScript 실행
- 입력 지연 (메인 스레드 바쁨)

### 긴 작업 분할
```javascript
// scheduler.postTask API로 작업 우선순위 제어
scheduler.postTask(() => {
  // 사용자 입력에 즉시 반응해야 하는 작업
}, { priority: 'user-blocking' });

scheduler.postTask(() => {
  // 백그라운드 작업 (분석 데이터 등)
}, { priority: 'background' });
```

### 우선순위 종류
| 우선순위 | 용도 |
|---------|------|
| `user-blocking` | UI 업데이트, 즉각 반응 필요 |
| `user-visible` | 빠르게 처리되어야 할 렌더링 |
| `background` | 분석, 캐싱 등 백그라운드 작업 |

### React 불필요한 리렌더링 방지
```tsx
// React.memo로 컴포넌트 메모이제이션
const ExpensiveComponent = React.memo(({ data }) => {
  return <div>{/* ... */}</div>;
});

// useCallback으로 함수 참조 유지
const handleClick = useCallback(() => {
  // 핸들러 로직
}, [dependencies]);
```

---

## CLS (Cumulative Layout Shift)

페이지 로딩 중 예상치 못한 레이아웃 이동 점수. **0.1 이하**가 목표.

### 주요 발생 원인
- 크기가 지정되지 않은 이미지/영상
- 웹 폰트 로딩 (FOUT/FOIT)
- 동적 콘텐츠 삽입 (광고, 배너)

### 미디어 요소 공간 예약
```tsx
// 이미지에 width/height 명시
<img src="/photo.jpg" width={800} height={600} />

// 또는 aspect-ratio 사용
<style>
  .image-container {
    aspect-ratio: 16 / 9;
  }
</style>
```

### 폰트 로딩 최적화
```css
/* font-display 옵션 */
@font-face {
  font-family: 'MyFont';
  src: url('/fonts/myfont.woff2') format('woff2');
  font-display: swap;    /* 빠른 텍스트 표시, 교체 시 이동 가능 */
  /* font-display: optional; */ /* 느린 연결에서 웹폰트 로드 안 함 */
}
```

**폴백 폰트 최적화**: 웹 폰트와 시각적 측정치가 유사한 시스템 폰트를 폴백으로 지정하여 swap 시 이동 최소화

### 동적 콘텐츠
```css
/* 광고/배너에 최소 높이 지정 */
.ad-slot {
  min-height: 250px;
}
```

---

## 측정 및 모니터링

### 실험실 vs 필드 데이터
- **실험실 데이터**: Lighthouse (통제 환경, 개발/디버깅용)
- **필드 데이터**: 실제 사용자 환경 (SEO 순위 기준)

### web-vitals 라이브러리로 RUM 구현
```typescript
import { onCLS, onINP, onLCP } from 'web-vitals';

function sendToAnalytics({ name, value, id }) {
  const body = JSON.stringify({ metric: name, value, id });
  const url = '/api/analytics';

  // navigator.sendBeacon으로 페이지 언로드 중에도 전송 보장
  if (navigator.sendBeacon) {
    navigator.sendBeacon(url, body);
  } else {
    fetch(url, { body, method: 'POST', keepalive: true });
  }
}

onCLS(sendToAnalytics);
onINP(sendToAnalytics);
onLCP(sendToAnalytics);
```

---

## 임계값 요약

| 지표 | Good | Needs Improvement | Poor |
|------|------|-------------------|------|
| LCP | ≤ 2.5초 | 2.5초 ~ 4.0초 | > 4.0초 |
| INP | ≤ 200ms | 200ms ~ 500ms | > 500ms |
| CLS | ≤ 0.1 | 0.1 ~ 0.25 | > 0.25 |
