# MyGPT - AI 채팅 애플리케이션

Ollama 기반의 실시간 스트리밍 챗봇

## 기술 스택

- **Backend**: FastAPI, Ollama, Python
- **Frontend**: Next.js 15, React 19, TypeScript, Tailwind CSS

## 설치 및 실행

### 사전 요구사항
- Python 3.10+
- Node.js 18+
- [Ollama](https://ollama.ai) 설치 및 qwen2.5:7b 모델 다운로드

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 기능
- 실시간 스트리밍 채팅 (ChatGPT 스타일)
- 질문 언어와 동일하게 응답
- Chinese 응답 자동 차단
- 암호화폐 전문 지식 제공

## API 엔드포인트
- `POST /api/chat` - 스트리밍 채팅
- `POST /api/chat-complete` - 전체 응답
- `GET /health` - 헬스 체크

