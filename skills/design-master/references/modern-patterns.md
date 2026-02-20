# 2025 모던 디자인 패턴

최신 시각 트렌드, 고급 마이크로인터랙션, 모바일 UX 심화 패턴을 다룬다.

---

## 1. 최신 시각 트렌드

### Bento Grid

**정의:** 일본 도시락(벤토)처럼 관련 정보를 비대칭적인 그리드 기반 시각적 블록으로 구성하는 레이아웃.

**특징:**
- 한눈에 다양한 콘텐츠를 계층적으로 탐색
- 각 블록 크기/위치로 정보 중요도 시각적 표현
- 게슈탈트 '공통 영역의 원리' 실무 적용

**적합한 사용처:**
- 대시보드
- 포트폴리오 사이트
- 랜딩 페이지 기능 소개

```css
/* Bento Grid 기본 구조 */
.bento-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-template-rows: auto;
  gap: 1rem;
}

.bento-item-large {
  grid-column: span 2;
  grid-row: span 2;
}

.bento-item-wide {
  grid-column: span 2;
}

.bento-item-tall {
  grid-row: span 2;
}
```

---

### 글래스모피즘 (Glassmorphism)

**정의:** 반투명 배경에 `backdrop-filter: blur()` 효과로 '불투명한 유리' 같은 질감 구현.

**효과:**
- 시각적 계층과 깊이감 제공
- 전경 콘텐츠에 시선 집중
- 정보 우선순위 명확화

```css
.glass-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 1rem;
}

/* 다크모드 */
.dark .glass-card {
  background: rgba(0, 0, 0, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.1);
}
```

---

### 대형 타이포그래피

**정의:** 크고 굵은 폰트로 핵심 메시지나 브랜드 개성 전달.

**주의사항:**
- 가독성 유지 범위 내 신중 사용
- WCAG 색상 대비 기준 준수
- 모바일에서 폰트 크기 조정 필수

```css
.hero-title {
  font-size: clamp(2.5rem, 8vw, 6rem);
  font-weight: 800;
  line-height: 1.1;
  letter-spacing: -0.02em;
}
```

---

### OKLCH 색상 시스템

**정의:** 인간의 시각 인지 기반 색상 공간. Tailwind CSS v4.0 기본.

**핵심 이점: 지각적 균일성**
- 채도/색조 변경해도 인지 밝기 일정
- 접근성 높고 일관된 색상 팔레트 생성 용이

```css
/* OKLCH 형식: oklch(Lightness Chroma Hue) */
--primary: oklch(0.6 0.2 250);      /* 파랑 */
--primary-light: oklch(0.75 0.15 250); /* 밝은 파랑 */
--primary-dark: oklch(0.45 0.2 250);   /* 어두운 파랑 */
```

---

## 2. 고급 마이크로인터랙션

### 개요
마이크로인터랙션은 **도허티 임계값(400ms)** 실질적 적용.
- 사용자 행동에 즉각적 피드백
- 다음 행동을 자연스럽게 유도
- 긍정적 감성적 연결

---

### Framer Motion 레시피

#### 등장 애니메이션 (whileInView)
```tsx
import { motion } from "framer-motion";

<motion.div
  initial={{ opacity: 0, y: 20 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true, margin: "-100px" }}
  transition={{ duration: 0.5, ease: "easeOut" }}
>
  콘텐츠
</motion.div>
```

#### 상태 변화 애니메이션
```tsx
<motion.button
  whileHover={{ scale: 1.05 }}
  whileTap={{ scale: 0.95 }}
  transition={{ type: "spring", stiffness: 400, damping: 17 }}
>
  클릭
</motion.button>
```

#### 리스트 Stagger 애니메이션
```tsx
const container = {
  hidden: { opacity: 0 },
  show: {
    opacity: 1,
    transition: {
      staggerChildren: 0.1,
    },
  },
};

const item = {
  hidden: { opacity: 0, y: 20 },
  show: { opacity: 1, y: 0 },
};

<motion.ul variants={container} initial="hidden" animate="show">
  {items.map((i) => (
    <motion.li key={i} variants={item}>
      {i}
    </motion.li>
  ))}
</motion.ul>
```

#### AnimatePresence (퇴장 애니메이션)
```tsx
import { AnimatePresence, motion } from "framer-motion";

<AnimatePresence>
  {isVisible && (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      exit={{ opacity: 0, scale: 0.9 }}
    >
      모달 콘텐츠
    </motion.div>
  )}
</AnimatePresence>
```

---

### CSS View Transitions

**정의:** SPA에서 네이티브 앱 같은 부드러운 화면 전환 구현.

**효과:**
- 목록 → 상세 페이지 이동 시 이미지가 자연스럽게 확대/이동
- 컨텍스트 유지로 인지적 단절 방지

```css
/* 전환할 요소에 고유 이름 부여 */
.card-image {
  view-transition-name: hero-image;
}

/* 전환 애니메이션 커스터마이징 */
::view-transition-old(hero-image),
::view-transition-new(hero-image) {
  animation-duration: 0.3s;
  animation-timing-function: ease-in-out;
}
```

```tsx
// Next.js App Router에서 사용
import { useRouter } from "next/navigation";

const handleClick = () => {
  if (document.startViewTransition) {
    document.startViewTransition(() => {
      router.push("/detail");
    });
  } else {
    router.push("/detail");
  }
};
```

---

### 스크롤 기반 애니메이션

**주의사항:**
- 성능 부담 가능
- 일부 사용자 멀미 유발
- 키보드 네비게이션 방해 가능
- **`prefers-reduced-motion` 필수 존중**

```css
/* 접근성 준수 */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

```tsx
// Framer Motion에서 접근성 존중
import { useReducedMotion } from "framer-motion";

const shouldReduceMotion = useReducedMotion();

<motion.div
  animate={shouldReduceMotion ? {} : { y: scrollY * 0.5 }}
>
```

---

## 3. 모바일 UX 심화 패턴

### 제스처 인터랙션

#### 일반적인 패턴
| 제스처 | 동작 |
|--------|------|
| 왼쪽 스와이프 | 항목 삭제 |
| 오른쪽 스와이프 | 이전 화면 |
| 아래로 당기기 | Pull-to-Refresh |
| 롱 프레스 | 컨텍스트 메뉴 표시 |

#### 중요 원칙
**제스처는 눈에 보이지 않음** → 발견하기 어려움

```
필수: 제스처를 유일한 조작 방법으로 제공 금지
     항상 버튼 같은 명시적 시각적 대안(affordance) 함께 제공
```

---

### 하단 시트 패턴 (Bottom Sheet)

**정의:** 화면 하단에서 부드럽게 올라오는 UI 컴포넌트.

**장점:**
- 한 손 조작 시 **엄지손가락 접근성 우수**
- 화면 상단 메뉴보다 훨씬 접근하기 쉬움

**적합한 사용처:**
- 공유하기
- 필터 설정
- 항목 수정/삭제
- 현재 컨텍스트 관련 보조 액션

```tsx
// shadcn/ui Drawer 활용
import { Drawer, DrawerContent, DrawerTrigger } from "@/components/ui/drawer";

<Drawer>
  <DrawerTrigger>열기</DrawerTrigger>
  <DrawerContent>
    <div className="p-4">
      하단 시트 콘텐츠
    </div>
  </DrawerContent>
</Drawer>
```

---

### 터치 타겟 가이드라인

#### 최소 크기
| 플랫폼 | 최소 크기 |
|--------|----------|
| iOS (Apple HIG) | **44x44pt** |
| Android (Material) | **48x48dp** |

#### 최소 간격
**8pt (또는 dp) 이상** - 우발적 탭 방지

```css
/* 아이콘 버튼 예시 - 시각적으로 작아도 터치 영역 확보 */
.icon-button {
  width: 24px;
  height: 24px;
  padding: 12px; /* 총 48x48 터치 영역 */

  /* 또는 */
  min-width: 44px;
  min-height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

---

### Thumb Zone 최적화

**정의:** 한 손 조작 시 엄지손가락이 쉽게 닿는 영역.

**핵심 CTA는 화면 하단 배치**

```
     +-------------+
     |    어려움   |  ← 상단: 자주 사용 안 하는 기능
     |             |
     |    보통     |
     |             |
     |    쉬움     |  ← 하단: 핵심 CTA
     +-------------+
```

```tsx
// 고정 하단 CTA 버튼
<div className="fixed bottom-0 left-0 right-0 p-4 bg-background border-t">
  <Button className="w-full h-12 text-lg">
    지금 구매하기
  </Button>
</div>
```

---

### 모바일 폼 최적화

#### inputmode 활용
```html
<!-- 숫자 키패드 -->
<input type="text" inputmode="numeric" pattern="[0-9]*" />

<!-- 이메일 키보드 -->
<input type="email" inputmode="email" />

<!-- 전화번호 키패드 -->
<input type="tel" inputmode="tel" />

<!-- URL 키보드 -->
<input type="url" inputmode="url" />
```

#### autocomplete 활용
```html
<input type="text" name="name" autocomplete="name" />
<input type="email" autocomplete="email" />
<input type="tel" autocomplete="tel" />
<input type="text" autocomplete="address-line1" />
```

#### 키보드 회피
```css
/* 입력 필드가 키보드에 가려지지 않도록 */
input:focus {
  scroll-margin-bottom: 100px;
}
```

---

## 빠른 참조

### 시각 트렌드
| 트렌드 | 핵심 CSS |
|--------|----------|
| Bento Grid | `grid-template-columns: repeat(4, 1fr)` |
| 글래스모피즘 | `backdrop-filter: blur(10px)` |
| 대형 타이포 | `font-size: clamp(2.5rem, 8vw, 6rem)` |
| OKLCH | `oklch(L C H)` |

### Framer Motion
| 용도 | Prop |
|------|------|
| 등장 | `whileInView` |
| 호버 | `whileHover` |
| 클릭 | `whileTap` |
| 퇴장 | `AnimatePresence` + `exit` |

### 모바일 UX
| 항목 | 수치 |
|------|------|
| 터치 타겟 최소 | 44x44pt (iOS) / 48x48dp (Android) |
| 터치 간격 최소 | 8pt |
| 핵심 CTA 위치 | 화면 하단 |
