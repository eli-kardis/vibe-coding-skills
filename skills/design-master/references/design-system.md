# 디자인 시스템 가이드

디자인 토큰, 컴포넌트 계층, Tailwind 설정 등 프로덕션급 디자인 시스템 구축을 위한 가이드.

---

## 1. 토큰 체계 (Token Architecture)

### 개요
디자인 토큰은 색상, 간격, 타이포그래피 등 UI의 기본적인 시각적 값을 추상화하여 이름으로 관리하는 시스템.

**역할:**
- 디자인팀과 개발팀 간 **공통 언어**
- 애플리케이션 전체의 **시각적 일관성 보장**
- **Single Source of Truth** (단일 진실 공급원)
- 디자인 부채 감소, 신규 개발자 온보딩 가속화

---

### 토큰 종류 및 네이밍 컨벤션

#### 색상 토큰

##### 기본 토큰 (Primitive Tokens)
**"이 값은 무엇인가?"**에 답하는 토큰. 색상 자체의 값.

```css
--color-blue-500: oklch(0.55 0.2 255);
--color-gray-100: oklch(0.95 0.01 240);
--color-green-600: oklch(0.5 0.15 145);
```

##### 의미론적 토큰 (Semantic Tokens)
**"이 값은 무엇을 위한 것인가?"**에 답하는 토큰. UI에서의 역할/의도.

```css
--color-interactive-primary: var(--color-blue-500);
--color-background-surface: var(--color-gray-100);
--color-text-subtle: var(--color-gray-600);
--color-status-success: var(--color-green-600);
--color-status-error: var(--color-red-500);
```

**이점:** 브랜드 색상 변경 시 의미론적 토큰의 참조 값만 변경 → 전체 적용

---

#### 간격 토큰 (Spacing Tokens)

**4px 또는 8px 베이스 배수 시스템** 권장

```css
--spacing-1: 0.25rem;  /* 4px */
--spacing-2: 0.5rem;   /* 8px */
--spacing-3: 0.75rem;  /* 12px */
--spacing-4: 1rem;     /* 16px */
--spacing-6: 1.5rem;   /* 24px */
--spacing-8: 2rem;     /* 32px */
--spacing-12: 3rem;    /* 48px */
--spacing-16: 4rem;    /* 64px */
```

**이점:** 임의 숫자 사용 방지, 시각적으로 조화로운 리듬감

---

#### 타이포그래피 토큰

##### 개별 속성 토큰
```css
--font-size-xs: 0.75rem;   /* 12px */
--font-size-sm: 0.875rem;  /* 14px */
--font-size-base: 1rem;    /* 16px */
--font-size-lg: 1.125rem;  /* 18px */
--font-size-xl: 1.25rem;   /* 20px */
--font-size-2xl: 1.5rem;   /* 24px */
--font-size-3xl: 1.875rem; /* 30px */
--font-size-4xl: 2.25rem;  /* 36px */

--font-weight-normal: 400;
--font-weight-medium: 500;
--font-weight-semibold: 600;
--font-weight-bold: 700;

--line-height-tight: 1.25;
--line-height-normal: 1.5;
--line-height-relaxed: 1.75;
```

##### 복합 토큰 (조합)
```css
/* 예시: heading-large = 32px, bold, 1.2 행간 */
.heading-large {
  font-size: var(--font-size-4xl);
  font-weight: var(--font-weight-bold);
  line-height: var(--line-height-tight);
}
```

---

#### 그림자 토큰
```css
--shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
--shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1);
--shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1);
--shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1);
```

#### 반경 토큰
```css
--radius-sm: 0.25rem;  /* 4px */
--radius-md: 0.375rem; /* 6px */
--radius-lg: 0.5rem;   /* 8px */
--radius-xl: 0.75rem;  /* 12px */
--radius-2xl: 1rem;    /* 16px */
--radius-full: 9999px;
```

---

## 2. 컴포넌트 계층 (Component Hierarchy)

### 개요
원자적인(Atomic) 기본 요소부터 시작하여 조합해 더 복잡한 패턴을 만드는 **상향식(bottom-up) 접근**.

**이점:**
- 코드 재사용성 극대화
- 중복 최소화
- 시스템의 예측 가능성과 확장성 보장

---

### Primitive → Composite → Pattern 구조

#### 1. Primitive (원자)
UI를 구성하는 가장 작고 **더 이상 분해할 수 없는** 기본 단위.

```
예시: <Button>, <Input>, <Icon>, <Checkbox>, <Avatar>, <Badge>
```

특징:
- 디자인 토큰 값을 직접 사용
- 자체적인 상태(state) 가질 수 있음

#### 2. Composite (분자)
하나 이상의 Primitive 컴포넌트들을 조합하여 **특정 기능을 수행**하는 UI 요소.

```
예시:
- 검색 폼: <Input> + <Button>
- 레이블 입력 필드: <Label> + <Input>
- 아바타 그룹: <Avatar> + <Avatar> + ...
```

특징: 구체적인 맥락을 가지기 시작

#### 3. Pattern (유기체)
여러 Primitive 및 Composite 컴포넌트들을 조합하여 **페이지의 한 섹션**을 구성하는 큰 단위의 UI 블록.

```
예시:
- 헤더: <Logo> + <Navigation> + <SearchForm>
- 상품 카드 목록: <Card> 컴포넌트들의 집합
- 사용자 프로필 섹션: <Avatar> + <UserInfo> + <ActionButtons>
```

특징: 사용자가 특정 과업을 수행하는 데 필요한 인터페이스

---

### 변형(Variants)과 커스터마이징

디자인 시스템은 **엄격한 규칙 + 유연성** 균형 필요.

#### shadcn/ui 스타일 Variants 패턴
```tsx
// 버튼 변형 예시
<Button variant="default">기본</Button>
<Button variant="destructive">삭제</Button>
<Button variant="outline">외곽선</Button>
<Button variant="ghost">고스트</Button>

<Button size="sm">작은</Button>
<Button size="default">기본</Button>
<Button size="lg">큰</Button>
```

#### cva (class-variance-authority) 활용
```tsx
import { cva } from "class-variance-authority";

const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-md font-medium transition-colors",
  {
    variants: {
      variant: {
        default: "bg-primary text-primary-foreground hover:bg-primary/90",
        destructive: "bg-destructive text-destructive-foreground hover:bg-destructive/90",
        outline: "border border-input bg-background hover:bg-accent",
        ghost: "hover:bg-accent hover:text-accent-foreground",
      },
      size: {
        sm: "h-9 px-3 text-sm",
        default: "h-10 px-4 py-2",
        lg: "h-11 px-8 text-lg",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "default",
    },
  }
);
```

---

## 3. Tailwind CSS v4.0 설정

### CSS-First 설정 방식

Tailwind CSS v4.0의 핵심 변화: **JavaScript 설정 파일 완전 제거**

모든 커스터마이징을 메인 CSS 파일 내 `@theme` 지시어로 처리.

**이점:**
- 설정 분산 방지
- CSS 단일 컨텍스트에서 디자인 시스템 관리
- 개발 경험 간소화

---

### globals.css 구조 예시

```css
/* 1. Tailwind 기본 스타일 가져오기 */
@import "tailwindcss";

/* 2. @theme 블록에서 모든 디자인 토큰 정의 */
@theme {
  /* 폰트 */
  --font-sans: "Pretendard", sans-serif;
  --font-display: "Satoshi", sans-serif;

  /* 색상 (OKLCH 색 공간) */
  --color-brand-primary: oklch(0.84 0.18 117.33);
  --color-brand-secondary: oklch(0.7 0.15 200);
  --color-text-primary: oklch(0.2 0.01 240);
  --color-text-subtle: oklch(0.5 0.01 240);
  --color-background-default: oklch(0.99 0.005 240);
  --color-background-surface: oklch(0.97 0.005 240);

  /* 간격 (8px 베이스) */
  --spacing-1: 0.25rem;
  --spacing-2: 0.5rem;
  --spacing-4: 1rem;
  --spacing-8: 2rem;

  /* 반경 */
  --radius-default: 0.5rem;
  --radius-lg: 0.75rem;

  /* 브레이크포인트 */
  --breakpoint-3xl: 1920px;
}

/* 3. 커스텀 유틸리티 클래스 (필요 시) */
@theme {
  .text-balance {
    text-wrap: balance;
  }
}
```

---

### OKLCH 색상 시스템

Tailwind CSS v4.0 기본 색상 공간.

#### OKLCH vs HSL

| 특징 | HSL | OKLCH |
|------|-----|-------|
| 지각적 균일성 | 낮음 | 높음 |
| 채도 변경 시 밝기 변화 | 있음 | 없음 |
| 접근성 팔레트 생성 | 어려움 | 쉬움 |

**OKLCH 형식:**
```css
oklch(L C H)
/* L: Lightness (0-1) */
/* C: Chroma (0-0.4) */
/* H: Hue (0-360) */
```

#### 예시
```css
--color-blue-500: oklch(0.55 0.2 255);
--color-green-500: oklch(0.55 0.2 145);
--color-red-500: oklch(0.55 0.2 25);
```

---

## 빠른 참조

### 토큰 네이밍 규칙
```
--{category}-{property}-{variant}

예시:
--color-text-primary
--color-background-surface
--spacing-4
--font-size-lg
--radius-md
--shadow-lg
```

### 컴포넌트 계층
```
Primitive (원자) → Composite (분자) → Pattern (유기체)
<Button>       → <SearchForm>     → <Header>
```

### Tailwind v4.0 핵심
```
1. tailwind.config.js 제거
2. @import "tailwindcss" 사용
3. @theme 블록에서 토큰 정의
4. OKLCH 색상 공간 활용
```
