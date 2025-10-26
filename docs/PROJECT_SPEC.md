# Crypto ChatGPT - 프로젝트 기획서

## 📋 프로젝트 개요

### 프로젝트명
**Crypto ChatGPT** - Ollama 기반 암호화폐 전문 AI 챗봇

### 목표
X(Twitter)와 Telegram에서 실시간 암호화폐 정보를 수집하고, Ollama LLM을 활용하여 사용자에게 최신 크립토 인사이트를 제공하는 RAG 기반 AI 챗봇 구축

### 핵심 가치 제안
- **실시간성**: X와 Telegram에서 가장 빠른 암호화폐 정보 수집
- **정확성**: RAG를 통한 최신 문서/뉴스/공식 문서 기반 답변
- **프라이버시**: Ollama 로컬 실행으로 데이터 프라이버시 보장
- **전문성**: 암호화폐 특화 프롬프트 엔지니어링

---

## 🏗️ 기술 스택

### Backend
- **언어**: Python 3.11+
- **프레임워크**: FastAPI
- **LLM**: Ollama (llama3.1, mistral, 또는 qwen2.5)
- **벡터 DB**: ChromaDB
- **데이터 수집**:
  - X API (Twitter API v2) 또는 Apify/Scraper
  - Telegram Bot API
- **임베딩**: sentence-transformers (all-MiniLM-L6-v2)
- **스케줄링**: APScheduler
- **비동기 처리**: asyncio, aiohttp

### Frontend
- **프레임워크**: Next.js 14+ (App Router)
- **언어**: TypeScript
- **UI 라이브러리**:
  - Tailwind CSS
  - shadcn/ui
  - Radix UI
- **상태 관리**: Zustand 또는 Context API
- **실시간 통신**: WebSocket (Socket.io)
- **차트**: Recharts 또는 TradingView Widget

### Infrastructure
- **컨테이너**: Docker, Docker Compose
- **데이터베이스**:
  - PostgreSQL (사용자 데이터, 메타데이터)
  - Redis (캐싱, 세션)
- **파일 저장소**: 로컬 스토리지 (추후 S3)

---

## 🎯 핵심 기능 명세

### Phase 1: MVP (4주)

#### 1.1 기본 인프라 구축
- [x] 프로젝트 구조 설계
- [ ] Ollama 설치 및 모델 설정
- [ ] FastAPI 백엔드 기본 구조
- [ ] Next.js 프론트엔드 기본 구조
- [ ] Docker 환경 구성

#### 1.2 기본 챗봇 기능
- [ ] Ollama와 FastAPI 연동
- [ ] 기본 채팅 인터페이스 (Next.js)
- [ ] WebSocket 실시간 통신
- [ ] 대화 이력 관리
- [ ] 스트리밍 응답 구현

#### 1.3 암호화폐 기본 정보 제공
- [ ] CoinGecko API 연동
- [ ] 실시간 시세 조회
- [ ] 기본 암호화폐 정보 (시가총액, 거래량 등)
- [ ] 간단한 차트 표시

### Phase 2: X(Twitter) 통합 (3주)

#### 2.1 X 데이터 수집
- [ ] Twitter API v2 인증 설정
- [ ] 주요 크립토 인플루언서 리스트 관리
  - @VitalikButerin, @cz_binance, @elonmusk 등
- [ ] 키워드 기반 트윗 수집
  - Bitcoin, Ethereum, Altcoin, DeFi, NFT 등
- [ ] 트윗 필터링 (스팸 제거, 신뢰도 점수)
- [ ] 실시간 스트리밍 구현

#### 2.2 X 데이터 처리
- [ ] 트윗 전처리 (해시태그, 멘션, URL 처리)
- [ ] 감성 분석 (긍정/부정/중립)
- [ ] 중요도 점수 계산 (리트윗, 좋아요, 팔로워 수)
- [ ] 임베딩 생성 및 벡터 DB 저장
- [ ] 중복 제거 및 클러스터링

#### 2.3 X 데이터 활용
- [ ] RAG 파이프라인에 X 데이터 통합
- [ ] "최근 X에서 화제인 코인은?" 쿼리 처리
- [ ] 트렌딩 토픽 추출 및 요약
- [ ] 인플루언서 의견 요약

### Phase 3: Telegram 통합 (2주)

#### 3.1 Telegram 데이터 수집
- [ ] Telegram Bot API 설정
- [ ] 주요 크립토 채널/그룹 모니터링
  - @CryptoNews, @BinanceAnnouncements 등
- [ ] 메시지 수집 및 저장
- [ ] 이미지/문서 다운로드 및 처리

#### 3.2 Telegram 데이터 처리
- [ ] 메시지 전처리
- [ ] 중요 공지사항 필터링
- [ ] 임베딩 및 벡터 DB 저장
- [ ] 채널별 신뢰도 가중치

### Phase 4: 고급 RAG 시스템 (3주)

#### 4.1 문서/뉴스 크롤링
- [ ] 크립토 뉴스 사이트 크롤러
  - CoinDesk, CoinTelegraph, The Block 등
- [ ] 프로젝트 공식 문서 수집
  - GitHub, GitBook, Medium
- [ ] 백서(Whitepaper) 파싱 (PDF)
- [ ] 자동 업데이트 스케줄러

#### 4.2 RAG 엔진 고도화
- [ ] 하이브리드 검색 (Semantic + Keyword)
- [ ] 리랭킹 (Re-ranking) 알고리즘
- [ ] 컨텍스트 윈도우 최적화
- [ ] 소스 인용 (Citation) 기능
- [ ] 시간 가중치 (최신 정보 우선)

#### 4.3 프롬프트 엔지니어링
- [ ] 암호화폐 전문 시스템 프롬프트
- [ ] Few-shot 예제 추가
- [ ] 체인 오브 쏘트(Chain-of-Thought) 구현
- [ ] 멀티 에이전트 시스템 (정보 수집/분석/요약)

### Phase 5: 고급 기능 (4주)

#### 5.1 포트폴리오 관리
- [ ] 사용자 포트폴리오 추가/수정
- [ ] 실시간 포트폴리오 평가
- [ ] 손익 계산 및 분석
- [ ] 알림 설정 (가격 알림, 뉴스 알림)

#### 5.2 기술적 분석
- [ ] 차트 패턴 인식
- [ ] 지표 계산 (RSI, MACD, 볼린저 밴드)
- [ ] AI 기반 분석 제공

#### 5.3 커뮤니티 기능
- [ ] 사용자 대화 공유
- [ ] 인사이트 북마크
- [ ] 커뮤니티 피드

---

## 📊 데이터 소스 및 수집 전략

### X(Twitter) 수집 전략

#### 주요 타겟
1. **크립토 인플루언서** (팔로워 100K+)
   - Vitalik Buterin, CZ, Michael Saylor 등
   - 실시간 스트리밍 또는 15분마다 폴링

2. **프로젝트 공식 계정**
   - @ethereum, @Bitcoin, @solana 등
   - 중요 공지사항 우선순위

3. **크립토 뉴스 매체**
   - @CoinDesk, @Cointelegraph, @TheBlock__ 등

4. **키워드 검색**
   - "Bitcoin", "Ethereum", "DeFi", "NFT", "Altcoin"
   - "#crypto", "#blockchain", "#web3"

#### API 제약 및 대안
- **Twitter API v2 Free Tier**: 월 500 트윗 제한
- **대안**:
  - Twitter API Pro ($5,000/월) 또는 Enterprise
  - Apify Twitter Scraper
  - nitter 인스턴스 활용
  - Puppeteer/Playwright 크롤링 (법적 검토 필요)

### Telegram 수집 전략

#### 주요 타겟
1. **공식 공지 채널**
   - Binance Announcements
   - Coinbase Announcements
   - 프로젝트별 공식 채널

2. **크립토 뉴스 채널**
   - CryptoNews
   - DeFi News
   - NFT News

3. **알파 그룹** (프리미엄 정보)
   - 초기 단계에서는 공개 채널만
   - 추후 유료 알파 그룹 통합 검토

#### 수집 방법
- Telethon 또는 Pyrogram 라이브러리
- 채널별 메시지 스트리밍
- 미디어 파일 다운로드 및 OCR

### 문서/뉴스 크롤링

#### 타겟 사이트
1. **뉴스**
   - CoinDesk, CoinTelegraph, The Block
   - Decrypt, BeInCrypto

2. **공식 문서**
   - Ethereum Docs, Solana Docs
   - Uniswap Docs, Aave Docs

3. **백서**
   - Bitcoin Whitepaper
   - Ethereum Yellowpaper
   - 주요 DeFi/NFT 프로젝트 백서

#### 크롤링 전략
- RSS 피드 활용
- Sitemap 기반 크롤링
- 주기: 뉴스 1시간마다, 문서 1일 1회

---