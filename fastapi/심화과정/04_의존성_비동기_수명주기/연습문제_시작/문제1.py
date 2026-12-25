# 문제 1. 쿼리 lang(기본 "ko")을 읽는 의존성 get_lang을 만들고, /hello와 /bye 두 API가 이를 함께 써서 언어별 인사를 돌려주게 하세요.

from typing import Annotated  # 타입 힌트에 Depends 같은 정보를 덧붙이는 도구
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

def get_lang(lang: str = "ko") -> str:          # 의존성: 쿼리 lang 을 읽어 정리
    # TODO 1: lang 이 "ko" 나 "en" 이면 그대로, 모르는 언어면 "ko" 를 return 해요 (값1 if 조건 else 값2)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

Lang = Annotated[str, Depends(get_lang)]        # "get_lang 결과를 넣어 줘" 라는 표시

@app.get("/hello")                              # GET /hello
def hello(lang: Lang):                          # FastAPI 가 get_lang 을 먼저 실행
    # TODO 2: lang 이 "ko" 이면 {"msg": "안녕하세요"}, 아니면 {"msg": "Hello"} 를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.get("/bye")                                # GET /bye
def bye(lang: Lang):                            # 같은 의존성을 다시 쓰기
    # TODO 3: lang 이 "ko" 이면 {"msg": "안녕히 가세요"}, 아니면 {"msg": "Goodbye"} 를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 4: ① client.get("/hello") 의 .json() 을 출력해요 (lang 을 안 주면 "ko")
#         ② client.get("/bye?lang=en") 의 .json() 을 출력해요

# ▶ 이렇게 나오면 성공
#   {'msg': '안녕하세요'}
#   {'msg': 'Goodbye'}
