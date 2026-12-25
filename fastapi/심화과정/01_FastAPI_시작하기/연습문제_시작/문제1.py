# 문제 1. GET /square/{n}에 정수 n을 받아 {"n": n, "square": n의 제곱}을 돌려주는 앱을 만들고, TestClient로 n=7을 요청해 보세요.

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.get("/square/{n}")                         # {n} = 주소 속 빈칸 (경로 매개변수)
def square(n: int):                             # n: int → 숫자로 바꿔서 받아요
    # TODO 1: 사전 {"n": n, "square": n 의 제곱} 을 return 해요 (사전을 돌려주면 FastAPI 가 JSON 으로 바꿔 줘요)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 2: client.get("/square/7") 로 요청을 보내고, 응답에 .json() 을 붙여 내용을 출력해요

# ▶ 이렇게 나오면 성공
#   {'n': 7, 'square': 49}
