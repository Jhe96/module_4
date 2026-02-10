# 개발 로그 (Development Log)

## Feature 1: User Model and Database Schema

### 📋 개요
사용자 인증 시스템의 기초가 되는 데이터베이스 모델과 스키마를 구현합니다.

### 🎯 목표
- 사용자 등록 및 로그인 기능을 위한 데이터 레이어 구축
- 백엔드 User 모델 (SQLAlchemy) 생성
- 백엔드 User 스키마 (Pydantic) 생성
- 프론트엔드 User 타입 (TypeScript) 생성

### 📁 변경된 파일

#### 백엔드
1. **`backend/requirements.txt`**
   - `email-validator>=2.0.0` 추가 (Pydantic EmailStr 타입 지원)

2. **`backend/app/models/user.py`** (신규)
   - SQLAlchemy User 모델 정의
   - 필드: id, username, email, hashed_password, created_at, updated_at
   - username과 email에 unique 제약조건 및 인덱스 설정

3. **`backend/app/schemas/user.py`** (신규)
   - `UserCreate`: 회원가입용 스키마 (username, email, password)
   - `UserLogin`: 로그인용 스키마 (email_or_username, password)
   - `UserResponse`: API 응답용 스키마 (hashed_password 제외)

4. **`backend/app/models/__init__.py`**
   - User 모델 export 추가

5. **`backend/app/schemas/__init__.py`**
   - UserCreate, UserLogin, UserResponse export 추가

#### 프론트엔드
6. **`frontend/src/types/user.ts`** (신규)
   - `User`: 백엔드 UserResponse와 매칭되는 타입
   - `UserCreateData`: 회원가입 폼용 타입
   - `UserLoginData`: 로그인 폼용 타입

### 🔧 기술 세부사항

#### User Model (SQLAlchemy)
```python
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

**설계 결정:**
- username: 최대 50자, 고유값, 인덱스 (빠른 로그인 조회)
- email: 최대 255자, 고유값, 인덱스 (빠른 인증)
- hashed_password: bcrypt 해시 저장 (절대 평문 저장 안함)
- 타임스탬프: timezone 지원, 자동 생성/업데이트

#### User Schemas (Pydantic)
```python
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)

class UserLogin(BaseModel):
    email_or_username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime
    updated_at: datetime | None

    class Config:
        from_attributes = True
```

**설계 결정:**
- UserCreate: 입력값 검증 (username 3-50자, password 8자 이상)
- UserLogin: email 또는 username으로 유연한 로그인 지원
- UserResponse: 보안을 위해 hashed_password 제외

#### Frontend Types (TypeScript)
```typescript
export interface User {
  id: number;
  username: string;
  email: string;
  created_at: string;  // ISO 8601 문자열
  updated_at: string | null;
}

export interface UserCreateData {
  username: string;
  email: string;
  password: string;
}

export interface UserLoginData {
  email_or_username: string;
  password: string;
}
```

### 🗄️ 데이터베이스 마이그레이션

**동작 방식:**
- User 모델이 `models/__init__.py`를 통해 자동으로 발견됨
- `main.py`가 시작 시 `Base.metadata.create_all(bind=engine)` 호출
- `users` 테이블이 존재하지 않으면 자동 생성 (멱등성 보장)
- `main.py` 수정 불필요 - 기존 패턴이 자동으로 처리

**데이터베이스 위치:** `backend/app.db`

### ✅ 검증 단계

1. **의존성 설치**
   ```bash
   cd backend
   uv pip install -r requirements.txt
   ```

2. **백엔드 서버 시작**
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

3. **데이터베이스 테이블 확인**
   ```bash
   sqlite3 backend/app.db ".schema users"
   ```

4. **모델 임포트 테스트 (Python REPL)**
   ```python
   from app.models import User
   print(User.__tablename__)  # "users"
   ```

5. **스키마 검증 테스트 (Python REPL)**
   ```python
   from app.schemas import UserCreate
   user = UserCreate(username="testuser", email="test@example.com", password="password123")
   print(user.model_dump())
   ```

### 🔒 보안 고려사항

**현재 기능:**
- User 모델은 `hashed_password`만 저장 (평문 저장 절대 금지)
- username과 email에 데이터베이스 레벨 unique 제약조건
- EmailStr을 통한 이메일 검증 (Pydantic)
- Username 길이 검증 (3-50자)
- Password 길이 검증 (8자 이상)

**향후 기능:**
- Feature 2: JWT 유틸리티에서 비밀번호 해싱 구현 (passlib/bcrypt)
- Feature 3/4: auth 라우터에서 인증 로직 구현
- 회원가입 엔드포인트에서 중복 사용자 체크

### 📝 참고사항

- **라우터 없음**: 이 기능은 모델/스키마만 생성, API 엔드포인트는 미포함
- **비밀번호 해싱 없음**: Feature 2에서 passlib/bcrypt와 함께 추가 예정
- **Username 대소문자**: SQLite는 `=` 비교 시 대소문자 구분 (향후 고려사항)
- **Email 정규화**: 향후 라우터에서 이메일 소문자 변환 고려
- **마이그레이션 도구**: 프로젝트는 단순 `create_all()` 패턴 사용 (Alembic 미사용)

### 🔄 재사용한 기존 코드

- `backend/app/models/example.py`의 SQLAlchemy 모델 구조 패턴
- `backend/app/schemas/example.py`의 Pydantic 스키마 패턴
- `models/__init__.py` 및 `schemas/__init__.py`의 export 패턴
- `backend/app/database.py`의 데이터베이스 설정 (Base, engine, SessionLocal)

### 🚀 다음 단계

이 기능 완료 후:
1. ✅ Feature 1: User 모델과 스키마 (완료)
2. ⏭️ Feature 2: JWT 유틸리티 및 비밀번호 해싱
3. ⏭️ Feature 3: 회원가입 API 엔드포인트
4. ⏭️ Feature 4: 로그인 API 엔드포인트
5. ⏭️ Feature 5: 프론트엔드 회원가입/로그인 페이지

---

**작성일:** 2026-02-10
**상태:** ✅ 완료

---

## Feature 2: 비밀번호 해싱 및 JWT 유틸리티

### 📋 개요
사용자 비밀번호를 안전하게 해싱하고, JWT 토큰을 생성/검증하는 보안 유틸리티를 구현합니다.

### 🎯 목표
- bcrypt를 사용한 비밀번호 해싱 및 검증 함수 구현
- JWT 토큰 생성 및 검증 함수 구현
- 환경변수를 통한 보안 설정 관리 (SECRET_KEY, ALGORITHM)
- Feature 3 (회원가입), Feature 4 (로그인), Feature 5 (인증 미들웨어)의 기반 제공

### 📁 변경된 파일

#### 백엔드
1. **`backend/requirements.txt`**
   - `passlib[bcrypt]==1.7.4` 추가 (비밀번호 해싱)
   - `python-jose[cryptography]==3.3.0` 추가 (JWT 토큰)

2. **`backend/app/config.py`** (신규)
   - Pydantic Settings를 사용한 환경변수 관리
   - SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES 설정

3. **`backend/.env`** (신규)
   - JWT 설정: SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
   - git에서 제외됨 (.gitignore에 이미 포함)

4. **`backend/app/utils/__init__.py`** (신규)
   - utils 패키지 초기화 (빈 파일)

5. **`backend/app/utils/security.py`** (신규)
   - `hash_password(password: str) -> str`: bcrypt 해싱
   - `verify_password(plain_password: str, hashed_password: str) -> bool`: 비밀번호 검증
   - `create_access_token(data: dict, expires_delta: Optional[timedelta]) -> str`: JWT 생성
   - `verify_token(token: str) -> Optional[dict]`: JWT 검증

### 🔧 기술 세부사항

#### Configuration Management (config.py)
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

**설계 결정:**
- Pydantic Settings로 타입 안전한 설정 관리
- .env 파일 자동 로딩
- SECRET_KEY 누락 시 시작 시 에러 발생 (fail-fast)

#### Environment Variables (.env)
```env
SECRET_KEY=<생성된-랜덤-키-32자-이상>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**SECRET_KEY 생성:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

#### Security Utilities (security.py)

**1. Password Hashing (bcrypt)**
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """bcrypt를 사용하여 비밀번호 해싱"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """평문 비밀번호와 해시를 비교하여 검증"""
    return pwd_context.verify(plain_password, hashed_password)
```

**특징:**
- bcrypt 알고리즘 (업계 표준, 가장 안전)
- 기본 12 라운드 (보안과 성능 균형)
- 자동 salt 생성 (bcrypt 내장)

**2. JWT Token Management**
```python
from jose import JWTError, jwt
from datetime import datetime, timedelta

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """JWT 액세스 토큰 생성"""
    if "sub" not in data:
        raise ValueError("Token data must include 'sub' (subject) claim")

    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def verify_token(token: str) -> Optional[dict]:
    """JWT 토큰 검증 및 디코딩"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None
```

**특징:**
- `sub` (subject): 사용자 식별자 (email 또는 username)
- `exp` (expiration): 토큰 만료 시간
- 기본 만료: 30분 (설정 가능)
- UTC 시간 사용 (timezone 문제 방지)
- 에러 발생 시 None 반환 (graceful failure)

### 🔗 연동 방법

#### Feature 3 (회원가입 API)에서 사용:
```python
from app.utils.security import hash_password

hashed_password = hash_password(user.password)
db_user = User(username=user.username, email=user.email, hashed_password=hashed_password)
```

#### Feature 4 (로그인 API)에서 사용:
```python
from app.utils.security import verify_password, create_access_token

# 비밀번호 검증
if not verify_password(credentials.password, user.hashed_password):
    raise HTTPException(status_code=401, detail="Invalid credentials")

# 토큰 생성
access_token = create_access_token(data={"sub": user.email})
return {"access_token": access_token, "token_type": "bearer"}
```

#### Feature 5 (인증 미들웨어)에서 사용:
```python
from app.utils.security import verify_token

payload = verify_token(token)
if payload is None:
    raise HTTPException(status_code=401, detail="Invalid or expired token")
user_email = payload.get("sub")
```

### ✅ 검증 단계

1. **의존성 설치**
   ```bash
   cd backend
   uv pip install -r requirements.txt
   ```

2. **SECRET_KEY 생성**
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```
   출력된 키를 `.env` 파일에 복사

3. **비밀번호 해싱 테스트 (Python REPL)**
   ```python
   from app.utils.security import hash_password, verify_password

   password = "testpassword123"
   hashed = hash_password(password)
   print(f"Hashed: {hashed}")  # $2b$12$...

   print(verify_password(password, hashed))  # True
   print(verify_password("wrongpass", hashed))  # False
   ```

4. **JWT 토큰 테스트 (Python REPL)**
   ```python
   from app.utils.security import create_access_token, verify_token

   token = create_access_token({"sub": "test@example.com"})
   print(f"Token: {token}")  # eyJhbGciOiJIUzI1NiIs...

   payload = verify_token(token)
   print(f"Subject: {payload['sub']}")  # test@example.com
   print(f"Expiration: {payload['exp']}")  # Unix timestamp

   print(verify_token("invalid.token"))  # None
   ```

5. **Config 로딩 테스트**
   ```python
   from app.config import settings
   print(f"SECRET_KEY length: {len(settings.SECRET_KEY)}")  # 43+
   print(f"ALGORITHM: {settings.ALGORITHM}")  # HS256
   print(f"Expiration: {settings.ACCESS_TOKEN_EXPIRE_MINUTES}")  # 30
   ```

### 🔒 보안 고려사항

**비밀번호 보안:**
- ✅ bcrypt 알고리즘 사용 (업계 표준)
- ✅ 자동 salt 생성 (bcrypt 내장)
- ✅ 비밀번호 절대 로깅하지 않기
- ✅ 데이터베이스에 해시만 저장 (평문 저장 금지)
- ✅ 기본 12 라운드 (충분히 안전)

**JWT 토큰 보안:**
- ✅ 강력한 SECRET_KEY (32자 이상)
- ✅ 짧은 만료 시간 (30분)
- ✅ 토큰에 민감한 정보 저장 안 함
- ✅ HTTPS 사용 권장 (프로덕션)
- ✅ HS256 알고리즘 (HMAC-SHA256)

**설정 보안:**
- ✅ .env 파일 git 제외됨
- ✅ SECRET_KEY 환경별로 다르게 설정
- ✅ 설정 누락 시 시작 실패 (Pydantic 검증)

**에러 메시지 보안:**
- 로그인 실패 시 "Invalid credentials" 사용 (사용자 존재 여부 노출 안 함)
- 토큰 검증 실패 시 "Invalid or expired token" 사용

### 📝 참고사항

- **API 엔드포인트 없음**: 이 Feature는 유틸리티만 생성, API는 Feature 3/4에서 구현
- **Token refresh**: 액세스 토큰만 구현, 리프레시 토큰은 선택적 (향후 구현 가능)
- **Bcrypt rounds**: 기본 12 라운드 사용, 대부분의 경우 변경 불필요
- **JWT 알고리즘**: HS256 (HMAC-SHA256) 사용, 대칭키 방식
- **토큰 페이로드**: 최소한의 정보만 포함 (sub: email/username)

### 🔄 재사용한 기존 코드

- python-dotenv 이미 설치됨 (재사용)
- .gitignore에 .env 이미 포함됨 (재사용)
- User 모델의 hashed_password 필드 (String(255)) - bcrypt 해시 저장 가능
- 기존 라우터 패턴 (Depends, HTTPException) - Feature 3/4에서 재사용

### 🚀 다음 단계

이 기능 완료 후:
1. ✅ Feature 1: User 모델과 스키마 (완료)
2. 🔄 Feature 2: 비밀번호 해싱 및 JWT 유틸리티 (진행 중)
3. ⏭️ Feature 3: 회원가입 API (`/api/auth/register`) - `hash_password` 사용
4. ⏭️ Feature 4: 로그인 API (`/api/auth/login`) - `verify_password`, `create_access_token` 사용
5. ⏭️ Feature 5: 인증 미들웨어 (`get_current_user`) - `verify_token` 사용

---

**작성일:** 2026-02-10
**상태:** 📝 계획 완료, 구현 대기
