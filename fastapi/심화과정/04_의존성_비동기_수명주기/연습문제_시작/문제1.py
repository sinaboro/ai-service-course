# 문제 1. 쿼리 lang(기본 "ko")을 읽는 의존성 get_lang을 만들고, /hello와 /bye 두 API가 이를 함께 써서 언어별 인사를 돌려주게 하세요.

from typing import Annotated  # 타입 힌트에 Depends 같은 정보를 덧붙이는 도구
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

def get_lang(lang: str = "ko") -> str:          # 의존성: 쿼리 lang 을 읽어 정리
    # TODO 1: 모르는 언어면 "ko"
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

Lang = Annotated[str, Depends(get_lang)]        # "get_lang 결과를 넣어 줘" 라는 표시

@app.get("/hello")                              # GET /hello
def hello(lang: Lang):                          # FastAPI 가 get_lang 을 먼저 실행
    # TODO 2: 언어별 인사
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.get("/bye")                                # GET /bye
def bye(lang: Lang):                            # 같은 의존성을 다시 쓰기
    # TODO 3: 언어별 작별 인사
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 4: lang 을 안 주면 "ko"
#         ?lang=en → 영어

# ▶ 이렇게 나오면 성공
#   {'msg': '안녕하세요'}
#   {'msg': 'Goodbye'}
