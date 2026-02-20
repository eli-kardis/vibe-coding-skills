# Quality Checklist

feature-dev 워크플로우의 각 Phase별 품질 검증 체크리스트와 코드 리뷰 기준.

---

## Phase별 품질 게이트

### Phase 1: 탐색 (Exploration) 품질

```
□ 기존 유사 기능/패턴을 3개 이상 확인했는가?
□ 프로젝트 컨벤션 (네이밍, 구조) 파악했는가?
□ 의존성/라이브러리 현황 확인했는가?
□ 기존 테스트 패턴 확인했는가?
□ 영향받는 파일 범위 식별했는가?
```

### Phase 2: 설계 (Architecture) 품질

```
□ 2개 이상 설계 옵션을 비교했는가?
□ 비기능 요구사항 (성능, 접근성, SEO) 고려했는가?
□ 수정 파일 목록이 명확한가?
□ 새 의존성 추가 여부 결정했는가?
□ 테스트 전략 수립했는가?
□ 에러 처리 전략 수립했는가?
```

### Phase 3: 구현 (Implementation) 품질

```
□ 기존 패턴/컨벤션을 따르는가?
□ TypeScript 타입이 적절한가? (any 미사용)
□ 에러 핸들링이 존재하는가?
□ 입력 검증이 있는가? (사용자 입력, API 입력)
□ 접근성 요건 충족하는가? (alt, label, keyboard)
□ 반응형 디자인 적용했는가?
□ 하드코딩된 값이 없는가? (매직 넘버, URL 등)
□ 보안 취약점이 없는가? (XSS, CSRF, SQL Injection)
```

### Phase 4: 리뷰 (Review) 품질

```
□ 빌드 성공하는가? (npm run build)
□ TypeScript 에러 0개인가?
□ ESLint 경고/에러 없는가?
□ 불필요한 console.log 없는가?
□ 주석이 코드와 일치하는가?
□ 수정 범위가 요청과 일치하는가? (과도한 수정 없음)
```

### Phase 5: 테스트 (Testing) 품질

```
□ 단위 테스트 작성했는가? (핵심 로직)
□ 통합 테스트 작성했는가? (API, DB)
□ 엣지 케이스 테스트했는가?
□ 에러 케이스 테스트했는가?
□ 모든 테스트 통과하는가?
□ 기존 테스트가 깨지지 않았는가?
```

---

## 코드 리뷰 기준

### Critical (블로커 - 반드시 수정)

```
보안:
  C01: 사용자 입력 미검증 (XSS, Injection 가능)
  C02: 인증/인가 누락 (미인증 접근 가능)
  C03: 민감 정보 노출 (API 키, 토큰, 비밀번호)
  C04: 서버 전용 로직의 클라이언트 유출

정확성:
  C05: 비즈니스 로직 오류 (잘못된 계산, 조건)
  C06: 레이스 컨디션 (동시성 문제)
  C07: 무한 루프/리렌더 가능성
  C08: 데이터 손실 가능성 (누락된 저장, 잘못된 삭제)

빌드:
  C09: TypeScript 에러
  C10: 빌드 실패
```

### Major (높은 우선순위)

```
성능:
  M01: N+1 쿼리 패턴
  M02: 불필요한 리렌더링 (누락된 메모이제이션)
  M03: 대용량 번들 (dynamic import 미사용)
  M04: 이미지 미최적화 (next/image 미사용)
  M05: 워터폴 데이터 페칭

접근성:
  M06: 이미지 alt 누락
  M07: 폼 label 미연결
  M08: 키보드 접근 불가
  M09: 색상 대비 부족

유지보수:
  M10: 300줄 이상 컴포넌트
  M11: 5단계 이상 prop drilling
  M12: any 타입 사용
  M13: 하드코딩된 URL/API 키/매직넘버
```

### Minor (개선 사항)

```
코드 품질:
  m01: 불필요한 변수/import
  m02: 일관되지 않은 네이밍
  m03: 중복 코드 (3회 이상)
  m04: 불필요한 주석

스타일:
  m05: ESLint 경고
  m06: 일관되지 않은 포맷
  m07: 불필요한 console.log
  m08: TODO/FIXME 미해결
```

---

## 기능 유형별 체크리스트

### CRUD 기능

```
데이터 모델:
  □ DB 스키마 정의/확인
  □ TypeScript 타입 생성
  □ Zod 스키마 (입력 검증)
  □ RLS 정책 확인/추가

Create:
  □ 폼 컴포넌트 (react-hook-form + Zod)
  □ Server Action 또는 API Route
  □ 낙관적 업데이트 (선택)
  □ 성공/실패 토스트
  □ 리다이렉트 또는 리스트 갱신

Read:
  □ 목록 (페이지네이션, 정렬, 필터)
  □ 상세 (로딩 상태, 404 처리)
  □ 빈 상태 (Empty State)
  □ 에러 상태
  □ 스켈레톤 로딩

Update:
  □ 기존 데이터 프리필
  □ 변경 사항만 전송 (dirty fields)
  □ 동시 수정 충돌 처리 (선택)
  □ 성공 후 데이터 갱신

Delete:
  □ 확인 다이얼로그
  □ Soft delete vs Hard delete
  □ 연관 데이터 처리
  □ 성공 후 리스트 갱신
```

### 인증 기능

```
로그인:
  □ 이메일/비밀번호 검증
  □ 소셜 로그인 (Google, GitHub 등)
  □ 로그인 실패 에러 메시지
  □ 리다이렉트 (로그인 전 URL로)
  □ Remember me (선택)

회원가입:
  □ 이메일 중복 확인
  □ 비밀번호 강도 표시
  □ 이용약관 동의
  □ 이메일 인증 (선택)
  □ 온보딩 플로우 (선택)

로그아웃:
  □ 세션 정리
  □ 리다이렉트
  □ 캐시 무효화

보호된 라우트:
  □ 미들웨어에서 인증 확인
  □ 미인증 시 로그인 리다이렉트
  □ 권한별 접근 제어 (admin, member 등)
```

### 결제 기능

```
결제 플로우:
  □ 가격 표시 (통화 포맷)
  □ 결제 수단 선택
  □ Stripe Checkout / Payment Intent
  □ 웹훅 핸들러
  □ 결제 성공/실패 페이지
  □ 영수증/인보이스

구독:
  □ 플랜 선택 UI
  □ 업/다운그레이드
  □ 취소 플로우
  □ 구독 상태 동기화 (웹훅)
  □ 결제 실패 시 리커버리
  □ 평가판 (Trial) 처리

보안:
  □ 가격은 서버에서 검증
  □ 웹훅 서명 검증
  □ Idempotency key 사용
  □ PCI-DSS 준수 (카드 정보 미저장)
```

### 파일 업로드 기능

```
UI:
  □ 드래그 앤 드롭
  □ 파일 선택 버튼
  □ 미리보기 (이미지)
  □ 업로드 진행률
  □ 취소 버튼

검증:
  □ 파일 크기 제한
  □ 파일 유형 제한 (MIME type)
  □ 파일명 정제 (특수문자 제거)
  □ 클라이언트 + 서버 양쪽 검증

저장:
  □ Supabase Storage 또는 S3
  □ 고유 파일명 생성 (UUID)
  □ 폴더 구조 (user_id/type/)
  □ 접근 제어 (public vs private)

후처리:
  □ 이미지 리사이징 (선택)
  □ 썸네일 생성 (선택)
  □ DB에 메타데이터 저장
  □ 기존 파일 교체 시 이전 파일 삭제
```

---

## 성능 체크리스트

### 프론트엔드 성능

```
렌더링:
  □ 불필요한 리렌더 방지 (React DevTools Profiler)
  □ 목록 가상화 (100개 이상 아이템)
  □ 이미지 lazy loading
  □ 코드 스플리팅 (dynamic import)

네트워크:
  □ API 호출 최소화 (배치, 캐시)
  □ 이미지 최적화 (WebP, 적절한 크기)
  □ 폰트 최적화 (next/font)
  □ 프리페치 (Link prefetch, hover preload)

번들:
  □ 트리쉐이킹 확인
  □ 대용량 라이브러리 대체/제거
  □ CSS 최적화 (Tailwind purge)
```

### 백엔드 성능

```
DB:
  □ 인덱스 확인 (WHERE, JOIN 컬럼)
  □ N+1 쿼리 방지 (select 연관 데이터)
  □ 페이지네이션 적용
  □ 불필요한 컬럼 제외 (select 명시)

API:
  □ 응답 시간 < 200ms (P95)
  □ 적절한 캐싱 (Cache-Control, ISR)
  □ 에러 응답 구조화 (일관된 형식)
  □ Rate limiting
```

---

## 접근성 체크리스트

```
시맨틱 HTML:
  □ 적절한 heading 계층 (h1 → h2 → h3)
  □ nav, main, section, article 사용
  □ button vs a 올바른 사용
  □ ul/ol 리스트 사용

폼:
  □ 모든 input에 label 연결
  □ 에러 메시지 aria-describedby
  □ 필수 필드 aria-required
  □ autocomplete 속성

키보드:
  □ Tab 순서 논리적
  □ 모든 인터랙티브 요소 포커스 가능
  □ focus-visible 스타일 존재
  □ Escape로 모달/드롭다운 닫기

시각:
  □ 색상 대비 4.5:1 이상
  □ 색상만으로 정보 전달 안함
  □ 텍스트 크기 최소 16px
  □ prefers-reduced-motion 존중

스크린리더:
  □ 이미지 alt 텍스트
  □ 아이콘 버튼에 aria-label
  □ 로딩/상태 변화 aria-live
  □ 장식용 요소 aria-hidden
```

---

## SEO 체크리스트

```
메타데이터:
  □ 페이지별 고유 title
  □ 페이지별 고유 description (150자 이내)
  □ OG 이미지 (1200x630)
  □ canonical URL

구조:
  □ h1 페이지당 1개
  □ 시맨틱 HTML 사용
  □ 구조화 데이터 (JSON-LD)
  □ sitemap.xml 포함

기술:
  □ SSR/SSG 적용 (공개 페이지)
  □ 404 페이지 존재
  □ robots.txt 존재
  □ 모바일 반응형
```

---

## 보안 체크리스트

```
입력:
  □ 모든 사용자 입력 검증 (Zod)
  □ 파일 업로드 검증 (크기, 타입)
  □ URL 파라미터 검증
  □ SQL Injection 방지 (parameterized query)

인증:
  □ 모든 보호된 라우트에 인증 확인
  □ JWT 토큰 만료 처리
  □ CSRF 방지 (Server Action 기본 제공)
  □ 세션 하이재킹 방지

데이터:
  □ 민감 정보 환경변수로 관리
  □ 클라이언트에 서버 시크릿 미노출
  □ RLS 정책 적용
  □ 사용자별 데이터 격리

헤더:
  □ HTTPS 강제
  □ Content-Security-Policy
  □ X-Frame-Options
  □ X-Content-Type-Options
```

---

## 리뷰 결과 템플릿

```markdown
## Code Review: [기능명]

### 요약
- 전체 품질: [A/B/C/D/F]
- Critical: [N개]
- Major: [N개]
- Minor: [N개]

### Critical Issues
1. **C01** [파일:줄] - [설명]
   수정 방안: [코드 예시]

### Major Issues
1. **M01** [파일:줄] - [설명]
   수정 방안: [코드 예시]

### Minor Issues
1. **m01** [파일:줄] - [설명]

### 잘한 점
- [칭찬 1]
- [칭찬 2]

### 다음 단계
- [ ] Critical 수정 → 재리뷰
- [ ] Major 수정 → 머지 가능
- [ ] Minor → 백로그
```
