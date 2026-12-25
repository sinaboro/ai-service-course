# 문제 3. 문제 2의 API에 height=abc를 보내면 상태 코드가 무엇인지 출력하세요.

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.get("/bmi")                                # 쿼리로 키 · 몸무게 받기
def bmi(height: float, weight: float):          # float 로 못 바꾸면 FastAPI 가 거절
    # TODO 1: 문제 2 처럼 BMI 를 계산해 {"bmi": 소수 1자리 값} 을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 2: ① client.get() 으로 "/bmi?height=abc&weight=70" 을 요청하고 응답의 .status_code 를 출력해요
#         ② abc 는 숫자로 못 바꿔서, 함수가 실행되기 전에 FastAPI 가 거절해요

# ▶ 이렇게 나오면 성공
#   422
