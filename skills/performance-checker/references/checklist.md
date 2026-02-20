# Performance Checker 상세 체크리스트

배포 전 웹사이트 품질 보장을 위한 종합 체크리스트

---

## 1. 빌드 점검 체크리스트

### 필수 항목
- [ ] `npm run build` 성공
- [ ] TypeScript 컴파일 오류 없음
- [ ] ESLint 에러 없음

### 권장 항목
- [ ] ESLint 경고 0개
- [ ] 빌드 시간 2분 이내
- [ ] 정적 페이지 생성 완료

### 확인 명령어
```bash
# 빌드 실행
npm run build 2>&1 | tee build.log

# 에러 확인
grep -i "error" build.log

# 경고 확인
grep -i "warning" build.log
```

---

## 2. 파일 무결성 체크리스트

### 이미지 검증
- [ ] 모든 이미지 파일 유효함
- [ ] 깨진 이미지 없음
- [ ] 0바이트 파일 없음

### Import 검증
- [ ] 모든 import 경로 유효함
- [ ] 순환 의존성 없음
- [ ] 누락된 export 없음

### 링크 검증
- [ ] 내부 링크 모두 유효
- [ ] 외부 링크 접근 가능
- [ ] 앵커 링크 타겟 존재

### 확인 명령어
```bash
# 이미지 검증
find public -type f \( -name "*.png" -o -name "*.jpg" -o -name "*.jpeg" -o -name "*.gif" -o -name "*.webp" \) -exec file {} \;

# 0바이트 파일 검색
find . -type f -size 0 -not -path "./node_modules/*" -not -path "./.git/*"

# 내부 링크 패턴 추출
grep -roh 'href="/[^"]*"' --include="*.tsx" | sort | uniq
```

---

## 3. 성능 체크리스트

### 번들 크기
- [ ] 메인 번들 < 200KB (gzip)
- [ ] 청크 분할 적용됨
- [ ] 불필요한 의존성 제거됨

### 이미지 최적화
- [ ] Next.js Image 컴포넌트 사용
- [ ] 적절한 sizes 속성 지정
- [ ] WebP/AVIF 포맷 고려

### 로딩 성능
- [ ] 중요 CSS 인라인화
- [ ] 폰트 preload 적용
- [ ] lazy loading 적용

### 확인 명령어
```bash
# 번들 크기 확인
du -sh .next/static/chunks/

# unoptimized 이미지 수
grep -rn "unoptimized" --include="*.tsx" --include="*.ts" | wc -l

# 큰 의존성 확인
npm ls --prod --depth=0
```

---

## 4. 코드 품질 체크리스트

### 콘솔 출력
- [ ] console.log 제거됨 (개발용 제외)
- [ ] console.error 적절히 사용
- [ ] 민감한 정보 노출 없음

### API 사용
- [ ] deprecated API 미사용
- [ ] 최신 React 패턴 적용
- [ ] 안전한 데이터 처리

### 접근성
- [ ] alt 속성 누락 없음
- [ ] ARIA 라벨 적용
- [ ] 키보드 네비게이션 가능

### 확인 명령어
```bash
# console.log 검색
grep -rn "console\.log" --include="*.tsx" --include="*.ts" | grep -v node_modules

# deprecated 패턴
grep -rn "getInitialProps\|UNSAFE_" --include="*.tsx" | head -10

# alt 누락 검색
grep -rn "<img" --include="*.tsx" | grep -v "alt="
```

---

## 5. 보안 체크리스트

### 환경 변수
- [ ] .env 파일 gitignore 확인
- [ ] 클라이언트 노출 변수 NEXT_PUBLIC_ 접두사
- [ ] 민감한 키 서버 사이드만

### API 보안
- [ ] 인증 미들웨어 적용
- [ ] 입력 검증 구현
- [ ] CORS 설정 확인

### 확인 명령어
```bash
# .env 파일 확인
cat .gitignore | grep env

# 클라이언트 환경변수 검색
grep -rn "process.env" --include="*.tsx" | grep -v "NEXT_PUBLIC"
```

---

## 6. Core Web Vitals 체크리스트

### LCP (Largest Contentful Paint)
- [ ] LCP ≤ 2.5초
- [ ] LCP 이미지에 `fetchpriority="high"` 적용
- [ ] LCP 이미지에 `loading="lazy"` 미사용
- [ ] TTFB < 200ms

### INP (Interaction to Next Paint)
- [ ] INP ≤ 200ms
- [ ] Long Tasks (50ms+) 분할됨
- [ ] 불필요한 리렌더링 방지 (memo, useCallback)

### CLS (Cumulative Layout Shift)
- [ ] CLS ≤ 0.1
- [ ] 이미지/영상에 width/height 또는 aspect-ratio 지정
- [ ] 폰트 font-display 설정됨
- [ ] 동적 콘텐츠(광고, 배너)에 min-height 지정

### Lighthouse CI
- [ ] lighthouserc.json 설정됨
- [ ] GitHub Actions 워크플로우 설정됨
- [ ] 성능 예산 설정됨

### 확인 명령어
```bash
# Lighthouse CI로 CWV 측정
npm install -g @lhci/cli
lhci collect --url=http://localhost:3000

# 또는 Chrome DevTools에서 확인
# Performance 탭 → Core Web Vitals
```

---

## 7. 배포 준비 체크리스트

### 최종 확인
- [ ] 모든 테스트 통과
- [ ] 빌드 성공
- [ ] 환경 변수 설정 완료
- [ ] 도메인 설정 확인

### Vercel 배포 시
- [ ] vercel.json 설정 확인
- [ ] 환경 변수 Vercel에 등록
- [ ] 리다이렉트 규칙 확인

---

## 점검 결과 템플릿

```markdown
# 🔍 Performance Check Report
**프로젝트:** [프로젝트명]
**점검일:** [날짜]
**점검자:** Claude Code

## 요약
| 항목 | 상태 | 점수 |
|------|------|------|
| 빌드 | ✅/❌ | /10 |
| 파일 무결성 | ✅/❌ | /10 |
| 성능 | ✅/❌ | /10 |
| 코드 품질 | ✅/❌ | /10 |
| 보안 | ✅/❌ | /10 |
| Core Web Vitals | ✅/❌ | /10 |
| **총점** | | /60 |

## Core Web Vitals
| 지표 | 점수 | 상태 |
|------|------|------|
| LCP | X.X초 | ✅/⚠️/❌ |
| INP | Xms | ✅/⚠️/❌ |
| CLS | 0.XX | ✅/⚠️/❌ |

## 상세 결과
[각 카테고리별 상세 내용]

## 권장 조치
1. [긴급] ...
2. [권장] ...
3. [개선] ...
```
