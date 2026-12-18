# 문제 2. lifespan에서 app.state.counter = 0으로 시작하고, /visit를 부를 때마다 1씩 늘려 돌려주세요. 세 번 호출한 결과를 출력하세요.

from contextlib import asynccontextmanager  # lifespan(켜질 때 · 꺼질 때 할 일)을 만드는 도구
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구


@asynccontextmanager                        # 아래 함수를 lifespan(시작 · 종료 할 일)으로
async def lifespan(app: FastAPI):               # 앱이 켜지고 꺼질 때 할 일
    app.state.counter = 0                       # 켜질 때: 방문 수 0 으로 시작
    yield                                   # yield 위 = 켜질 때, 아래 = 꺼질 때


app = FastAPI(lifespan=lifespan)                # lifespan 을 앱에 연결


@app.get("/visit")                              # GET /visit
def visit(request: Request):                    # request.app = 이 앱
    request.app.state.counter += 1              # 부를 때마다 1 늘리기
    return {"count": request.app.state.counter}   # 지금 방문 수


with TestClient(app) as client:                 # with: lifespan 을 실행하며 켜기
    for _ in range(3):                          # 세 번 부르기
        print(client.get("/visit").json()["count"])   # 1, 2, 3
