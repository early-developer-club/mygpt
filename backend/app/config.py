"""
설정 파일 - .env 파일의 환경 변수를 읽어오는 역할

동작 원리:
1. .env 파일에서 OLLAMA_BASE_URL=http://localhost:11434 같은 값을 읽음
2. Settings 클래스의 속성으로 변환 (타입 체크 포함)
3. 다른 파일에서 settings.OLLAMA_BASE_URL 형태로 사용 가능
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    애플리케이션 설정 클래스

    프론트엔드 비유:
    - Next.js에서 process.env.NEXT_PUBLIC_API_URL 쓰는 것과 비슷
    - 하지만 타입 안전성이 보장됨 (TypeScript처럼)
    """

    # 백엔드 서버 설정
    BACKEND_PORT: int = 8000  # FastAPI가 실행될 포트
    ENVIRONMENT: str = "development"  # 개발/프로덕션 환경 구분

    # Ollama 설정
    OLLAMA_BASE_URL: str = "http://localhost:11434"  # Ollama 서버 주소
    OLLAMA_MODEL: str = "qwen2.5:7b"  # 사용할 AI 모델 이름

    # CORS 설정 (프론트엔드와 통신하기 위한 설정)
    CORS_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000,http://localhost:3001,http://127.0.0.1:3001"

    class Config:
        # .env 파일 경로 지정
        env_file = ".env"
        env_file_encoding = "utf-8"


# 설정 객체 생성 (싱글톤 패턴)
# 다른 파일에서 from app.config import settings로 import해서 사용
settings = Settings()
