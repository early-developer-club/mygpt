"""
FastAPI 메인 애플리케이션

프론트엔드 비유:
- Next.js의 pages/api/ 폴더 + Express.js의 app.js 역할
- API 라우트(엔드포인트)를 정의하는 곳

동작 흐름:
1. 사용자가 Next.js에서 fetch('http://localhost:8000/api/chat') 호출
2. FastAPI가 이 요청을 받아서 /chat 라우트로 전달
3. chat_endpoint() 함수 실행
4. Ollama Service를 통해 AI 응답 생성
5. 응답을 Next.js로 반환
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.config import settings
from app.services.ollama_service import ollama_service


# FastAPI 앱 생성 (Express의 const app = express()와 비슷)
app = FastAPI(
    title="Crypto ChatGPT API",
    description="Ollama 기반 암호화폐 전문 AI 챗봇 백엔드",
    version="0.1.0"
)


# CORS 설정 - Next.js에서 API 호출 가능하게 설정
# 프론트엔드 비유: Next.js API 라우트의 cors 설정과 비슷

# CORS_ORIGINS 설정을 파싱 (쉼표로 구분된 문자열을 리스트로 변환)
cors_origins = [origin.strip() for origin in settings.CORS_ORIGINS.split(",")] if settings.CORS_ORIGINS else ["*"]

# 테스트: origin을 명시적으로 설정
cors_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000", 
    "http://localhost:3001",
    "http://127.0.0.1:3001"
]

# 디버깅: CORS origins 출력
print(f"=== CORS Origins: {cors_origins} ===")
print(f"=== Setting CORS to allow: {cors_origins} ===")

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,  # config.py에서 설정한 origin들 사용
    allow_credentials=False,     # credentials 필요없음 (쿠키/인증 토큰 없이 통신)
    allow_methods=["*"],         # 모든 메서드 허용
    allow_headers=["*"],         # 모든 헤더 허용
)


# 요청 데이터 타입 정의 (TypeScript의 interface와 비슷)
class ChatRequest(BaseModel):
    """
    채팅 요청 데이터 구조

    프론트엔드에서 보내는 데이터:
    {
        "message": "비트코인이 뭐야?"
    }
    """
    message: str  # 사용자가 보낸 메시지


# 루트 엔드포인트 - 서버 상태 확인용
@app.get("/")
async def root():
    """
    기본 엔드포인트 - 서버가 정상 작동하는지 확인

    프론트엔드에서:
    fetch('http://localhost:8000/')
    -> { "message": "Crypto ChatGPT API", "status": "running" }

    동작:
    브라우저에서 http://localhost:8000/ 접속하면 JSON 응답
    """
    return {
        "message": "Crypto ChatGPT API",
        "status": "running",
        "model": settings.OLLAMA_MODEL
    }


# 헬스 체크 엔드포인트
@app.get("/health")
async def health_check():
    """
    서버 상태 체크 엔드포인트

    프론트엔드에서:
    fetch('http://localhost:8000/health')
    -> { "status": "healthy" }

    용도:
    - 서버가 살아있는지 확인
    - 배포 후 모니터링용
    """
    return {"status": "healthy"}


# 채팅 엔드포인트 (스트리밍 방식)
@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    """
    채팅 API - 사용자 메시지를 받아서 AI 응답 반환 (스트리밍)

    프론트엔드에서 호출:
    ```javascript
    const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: '비트코인이 뭐야?' })
    });

    // 스트리밍 응답 처리 (ChatGPT처럼 글자가 하나씩 나타남)
    const reader = response.body.getReader();
    while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        console.log(new TextDecoder().decode(value));
    }
    ```

    동작 흐름:
    1. 프론트엔드에서 { message: "비트코인이 뭐야?" } 전송
    2. FastAPI가 request.message 추출
    3. ollama_service.chat() 호출
    4. AI가 응답을 한 글자씩 생성 (yield)
    5. 생성된 글자를 즉시 프론트엔드로 전송 (StreamingResponse)
    6. 프론트엔드에서 실시간으로 화면에 표시

    Args:
        request: ChatRequest 객체 (message 포함)

    Returns:
        StreamingResponse - 스트리밍 텍스트 응답
    """

    async def generate():
        """
        제너레이터 함수 - AI 응답을 한 글자씩 yield

        프론트엔드 비유:
        async function* generate() {
            for await (const chunk of response) {
                yield chunk;
            }
        }
        """
        async for chunk in ollama_service.chat(request.message):
            # yield는 한 글자씩 반환하고 계속 실행
            # 프론트엔드가 즉시 받아서 화면에 표시 가능
            yield chunk

    # StreamingResponse로 감싸서 반환
    # 프론트엔드에서 ReadableStream으로 받을 수 있음
    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )


# 채팅 엔드포인트 (일반 방식 - 스트리밍 없이 전체 응답)
@app.post("/api/chat-complete")
async def chat_complete_endpoint(request: ChatRequest):
    """
    채팅 API - 전체 응답을 한 번에 반환

    프론트엔드에서 호출:
    ```javascript
    const response = await fetch('http://localhost:8000/api/chat-complete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: '비트코인이 뭐야?' })
    });
    const data = await response.json();
    console.log(data.response); // 전체 응답이 한 번에 옴
    ```

    차이점:
    - /api/chat: 글자가 하나씩 나타남 (ChatGPT 스타일)
    - /api/chat-complete: 로딩 후 전체 응답이 한 번에 나타남

    Args:
        request: ChatRequest 객체

    Returns:
        { "response": "AI의 전체 응답" }
    """
    response = await ollama_service.chat_complete(request.message)
    return {"response": response}


# 서버 실행 설정
if __name__ == "__main__":
    """
    이 파일을 직접 실행할 때 (python main.py)

    하지만 보통은 다음 명령어로 실행합니다:
    uvicorn app.main:app --reload --port 8000

    프론트엔드 비유:
    npm run dev (Next.js)
    node server.js (Node.js)
    """
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.BACKEND_PORT,
        reload=True  # 코드 변경 시 자동 재시작 (hot reload)
    )
