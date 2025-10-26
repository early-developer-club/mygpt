# 프롬프트 히스토리

## 2025-10-26

**1**: ollama를 이용하여 나만의 crypto chatgpt를 만드려고 해. 이걸 어떻게 만들지 생각해줘

**2**: 1. python, 2. 웹 (nextjs), 3. 암호화폐는 x와 telegram이 가장 정보가 빠른데 특히 x에서 정보를 가져오는걸 목표로 하고 있어. 문서/뉴스/독스는 기본으로 하고, 4. 이 답을 기반으로 docs/PROJECT_SPEC.md에 우선 기획서를 만들어줘

**3**: 필요없는거 싹 다 쳐냈으니까 다시 읽고 생각해보고, 지금까지 입력했던 프롬프트를 docs/PROMPT.md에 시간별로 시간: 프롬프트 형식으로 저장하고 앞으로도 작성할 때마다 수정해줘

**4**: ollama는 설치 완료 했고 mvp만 만들어보자 일단. x의 정보를 가져오려면 모델이 어떤건지 중요한가? 아니라면 rtx 4070을 사용하고 있으니 이에 맞는 모델을 다운받는게 가장 먼전가?

**5**: a부터 진행하자

**6**: 진짜 됐어

**7**: 아니 ollama 명령어가 되니까 그전부터 다시 하자

**8**: 내가 프론트엔드라 백엔드는 뭔지 몰라서 구현할 때 어떤 동작을 하는지 설명도 같이 부탁해

**9**: y

**10**: 다음 진행해줘

**11**: 프론트엔드 구현부터 가자 @design_principles.json 을 참고해서 디자인을 해줘. tailwind를 사용하자

**12**: 아래와 같은 에러가 프론트엔드에서 발생 중 - Tailwind CSS PostCSS 플러그인 에러

**13**: Specified module format (CommonJs) is not matching the module format of the source code (EcmaScript Modules) 라는 에러가 뜨는데 걍 시원하게 다 밀고 다시 설치해도 되고

**14**: 재설치 하면서 만들었던걸 다 지운거 같은데 복구 ㄱㄱ

**15**: fetch 에러가 뜨는뎅

**16**: CORS 에러 - Access to fetch at 'http://localhost:8000/api/chat' from origin 'http://localhost:3001' has been blocked by CORS policy

**17**: 안돼 계속 같은 에러야
