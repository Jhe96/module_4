# Login 기능 개발 계획

## 개요
사용자 인증(Authentication) 및 권한 관리를 위한 로그인 기능 구현

---

## Feature 1: 사용자 모델 및 데이터베이스 설계 ✅

### BE
- [x] User 모델 생성 (`backend/app/models/user.py`)
  - id, username, email, hashed_password, created_at 필드
- [x] User 스키마 생성 (`backend/app/schemas/user.py`)
  - UserCreate, UserResponse, UserLogin 스키마

### FE
- [x] User 타입 정의 (`frontend/src/types/user.ts`)

### Kernel
- N/A

**완료일:** 2026-02-10

---

## Feature 2: 비밀번호 해싱 및 JWT 유틸리티

### BE
- [ ] 비밀번호 해싱 함수 구현 (`backend/app/utils/security.py`)
  - bcrypt를 사용한 hash/verify 함수
- [ ] JWT 토큰 생성/검증 함수 구현
  - create_access_token, verify_token 함수
- [ ] 환경변수 설정 (SECRET_KEY, ALGORITHM)

### FE
- N/A

### Kernel
- N/A

---

## Feature 3: 회원가입 API

### BE
- [ ] 회원가입 엔드포인트 구현 (`backend/app/routers/auth.py`)
  - POST /api/auth/register
  - 이메일 중복 체크
  - 비밀번호 해싱 후 저장
- [ ] 회원가입 비즈니스 로직 (`backend/app/services/auth.py`)

### FE
- N/A (Feature 6에서 처리)

### Kernel
- N/A

---

## Feature 4: 로그인 API 및 토큰 발급

### BE
- [ ] 로그인 엔드포인트 구현 (`backend/app/routers/auth.py`)
  - POST /api/auth/login
  - 이메일/비밀번호 검증
  - JWT access_token 발급
- [ ] 로그인 실패 처리 (401 Unauthorized)

### FE
- N/A (Feature 5에서 처리)

### Kernel
- N/A

---

## Feature 5: 토큰 검증 및 인증 미들웨어

### BE
- [ ] 인증 dependency 구현 (`backend/app/dependencies/auth.py`)
  - get_current_user: Authorization 헤더에서 토큰 추출 및 검증
- [ ] 보호된 엔드포인트 예시
  - GET /api/auth/me (현재 사용자 정보 조회)

### FE
- N/A

### Kernel
- N/A

---

## Feature 6: 회원가입 페이지 구현

### BE
- N/A (Feature 3에서 완료)

### FE
- [ ] 회원가입 페이지 생성 (`frontend/src/app/register/page.tsx`)
- [ ] 회원가입 폼 컴포넌트 (`frontend/src/components/RegisterForm.tsx`)
  - 이메일, 비밀번호, 비밀번호 확인 입력 필드
  - 유효성 검증 (이메일 형식, 비밀번호 길이 등)
- [ ] API 연동 (POST /api/auth/register)
- [ ] 성공 시 로그인 페이지로 이동

### Kernel
- N/A

---

## Feature 7: 로그인 페이지 구현

### BE
- N/A (Feature 4에서 완료)

### FE
- [ ] 로그인 페이지 생성 (`frontend/src/app/login/page.tsx`)
- [ ] 로그인 폼 컴포넌트 (`frontend/src/components/LoginForm.tsx`)
  - 이메일, 비밀번호 입력 필드
- [ ] API 연동 (POST /api/auth/login)
- [ ] 로그인 성공 시 토큰 저장 (localStorage or Cookie)
- [ ] 홈페이지 또는 대시보드로 리다이렉트

### Kernel
- N/A

---

## Feature 8: 프론트엔드 인증 상태 관리

### BE
- N/A

### FE
- [ ] AuthContext 생성 (`frontend/src/contexts/AuthContext.tsx`)
  - 현재 사용자 상태 관리
  - login, logout, register 함수 제공
- [ ] useAuth 커스텀 훅 생성
- [ ] 토큰 자동 갱신 로직 (선택사항)
- [ ] axios 인터셉터 설정
  - 모든 요청에 Authorization 헤더 자동 추가

### Kernel
- N/A

---

## Feature 9: 보호된 라우트 및 페이지

### BE
- [ ] 보호된 API 엔드포인트 추가 예시
  - Depends(get_current_user) 적용

### FE
- [ ] ProtectedRoute 컴포넌트 생성 (`frontend/src/components/ProtectedRoute.tsx`)
  - 인증되지 않은 사용자는 로그인 페이지로 리다이렉트
- [ ] 대시보드 페이지 생성 (`frontend/src/app/dashboard/page.tsx`)
  - 로그인한 사용자만 접근 가능
- [ ] 네비게이션 바 업데이트
  - 로그인 상태에 따라 버튼 표시 (로그인/회원가입 vs 로그아웃)

### Kernel
- N/A

---

## Feature 10: 로그아웃 기능

### BE
- [ ] 로그아웃 엔드포인트 (선택사항)
  - JWT는 stateless이므로 클라이언트에서 토큰 삭제로 충분
  - 토큰 블랙리스트 구현 시 필요

### FE
- [ ] 로그아웃 버튼 구현
- [ ] 로그아웃 시 토큰 삭제 (localStorage/Cookie)
- [ ] AuthContext의 user 상태 초기화
- [ ] 로그인 페이지로 리다이렉트

### Kernel
- N/A

---

## 추가 고려사항

### 보안
- [ ] CORS 설정 확인
- [ ] HTTPS 사용 (프로덕션)
- [ ] 비밀번호 강도 정책
- [ ] Rate limiting (로그인 시도 제한)

### UX
- [ ] 로딩 상태 표시
- [ ] 에러 메시지 처리
- [ ] 폼 유효성 검증 피드백

### 테스트
- [ ] 백엔드 API 테스트 (pytest)
- [ ] 프론트엔드 컴포넌트 테스트 (Jest/React Testing Library)

---

## 개발 순서 권장

1. Feature 1, 2 (데이터베이스 및 유틸리티)
2. Feature 3, 4, 5 (백엔드 API 및 인증)
3. Feature 6, 7 (회원가입/로그인 UI)
4. Feature 8 (인증 상태 관리)
5. Feature 9, 10 (보호된 라우트 및 로그아웃)
