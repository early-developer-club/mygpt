"""
Ollama 서비스 - AI 모델과 통신하는 역할

프론트엔드 비유:
- fetch()나 axios로 외부 API 호출하는 것과 비슷
- 여기서는 Ollama API(localhost:11434)를 호출합니다

동작 흐름:
1. 사용자가 "비트코인이 뭐야?" 라고 물음
2. FastAPI가 이 서비스의 chat() 함수 호출
3. chat() 함수가 Ollama에게 질문 전달
4. Ollama가 AI로 답변 생성
5. 답변을 FastAPI로 반환
"""

import httpx
from typing import AsyncGenerator
from app.config import settings


class OllamaService:
    """
    Ollama AI와 통신하는 서비스 클래스

    프론트엔드에서 만드는 API 클라이언트와 비슷한 역할입니다.
    예: const apiClient = new ApiClient()
    """

    def __init__(self):
        """
        초기화 - Ollama 서버 주소와 모델 이름을 설정합니다

        프론트엔드 비유:
        constructor() { this.baseURL = 'http://api.example.com' }
        """
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL

    async def chat(self, message: str) -> AsyncGenerator[str, None]:
        """
        채팅 메시지를 Ollama에 보내고 스트리밍 응답을 받습니다

        Args:
            message: 사용자가 보낸 메시지 (예: "비트코인이 뭐야?")

        Yields:
            AI 응답을 한 글자씩 스트리밍으로 반환

        동작 원리:
        1. Ollama API에 POST 요청 보냄
        2. 응답을 실시간으로 받아서 (스트리밍)
        3. 한 줄씩 yield로 반환 (제너레이터 패턴)

        프론트엔드 비유:
        - fetch()로 스트리밍 응답 받는 것과 비슷
        - ChatGPT처럼 글자가 하나씩 나타나게 만드는 방법
        """

        # Ollama API 엔드포인트 URL
        url = f"{self.base_url}/api/generate"

        # 강화된 시스템 프롬프트 (중국어 차단 및 언어 일치 강제)
        system_prompt = """CRITICAL INSTRUCTIONS:
1. You MUST respond in the EXACT SAME LANGUAGE as the user's question
2. NEVER use Chinese characters (中文, 汉语) in your response
3. NEVER use Chinese language at all
4. If the question is in Korean, respond ONLY in Korean
5. If the question is in English, respond ONLY in English
6. If the question is in any other language, respond ONLY in that language
7. DO NOT include Chinese translations or explanations
8. DO NOT mix languages - use ONLY the same language as the question
9. This is MANDATORY - violating this will be considered a critical error"""

        # 요청 데이터 (JSON)
        payload = {
            "model": self.model,  # qwen2.5:7b
            "system": system_prompt,  # 시스템 프롬프트를 별도 파라미터로 설정
            "prompt": message,    # 사용자 질문 (시스템 프롬프트와 분리)
            "stream": True        # 스트리밍 모드 (한 글자씩 받기)
        }
        # httpx로 비동기 HTTP 요청 (fetch와 비슷)
        async with httpx.AsyncClient() as client:
            # POST 요청을 보내고 스트리밍으로 응답 받음
            async with client.stream("POST", url, json=payload, timeout=60.0) as response:
                # 응답을 한 줄씩 읽기
                async for line in response.aiter_lines():
                    if line:
                        # JSON 파싱
                        import json
                        try:
                            data = json.loads(line)
                            # Ollama 응답에서 실제 텍스트 추출
                            if "response" in data:
                                # yield는 return과 비슷하지만,
                                # 한 번에 하나씩 값을 반환하고 계속 실행됨
                                yield data["response"]
                        except json.JSONDecodeError:
                            continue

    async def chat_complete(self, message: str) -> str:
        """
        스트리밍 없이 전체 응답을 한 번에 받습니다

        Args:
            message: 사용자 메시지

        Returns:
            완성된 AI 응답 전체

        프론트엔드 비유:
        - 일반적인 fetch().then(res => res.json())과 비슷
        - 로딩이 끝난 후 전체 결과를 한 번에 받음
        """

        # 강화된 시스템 프롬프트 (중국어 차단 및 언어 일치 강제)
        system_prompt = """CRITICAL INSTRUCTIONS:
1. You MUST respond in the EXACT SAME LANGUAGE as the user's question
2. NEVER use Chinese characters (中文, 汉语) in your response
3. NEVER use Chinese language at all
4. If the question is in Korean, respond ONLY in Korean
5. If the question is in English, respond ONLY in English
6. If the question is in any other language, respond ONLY in that language
7. DO NOT include Chinese translations or explanations
8. DO NOT mix languages - use ONLY the same language as the question
9. This is MANDATORY - violating this will be considered a critical error"""
        
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "system": system_prompt,  # 시스템 프롬프트를 별도 파라미터로 설정
            "prompt": message,        # 사용자 질문 (시스템 프롬프트와 분리)
            "stream": False  # 스트리밍 OFF
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload, timeout=60.0)
            response.raise_for_status()  # 에러 체크
            data = response.json()
            return data.get("response", "")


# 싱글톤 인스턴스 생성
# 다른 파일에서 from app.services.ollama_service import ollama_service로 import
ollama_service = OllamaService()
