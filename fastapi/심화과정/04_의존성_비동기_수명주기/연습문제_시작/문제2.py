# 문제 2. lifespan에서 app.state.counter = 0으로 시작하고, /visit를 부를 때마다 1씩 늘려 돌려주세요. 세 번 호출한 결과를 출력하세요.

from contextlib import asynccontextmanager  # lifespan(켜질 때 · 꺼질 때 할 일)을 만드는 도구
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

@asynccontextmanager                        # 아래 함수를 lifespan(시작 · 종료 할 일)으로
async def lifespan(app: FastAPI):               # 앱이 켜지고 꺼질 때 할 일
    # TODO 1: ① app.state.counter 를 0 으로 정해요 (app.state 는 앱 전체가 함께 쓰는 보관함)
    #         ② 그다음 줄에 yield 를 써요 (yield 위는 켜질 때, 아래는 꺼질 때 실행돼요)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

app = FastAPI(lifespan=lifespan)                # lifespan 을 앱에 연결

@app.get("/visit")                              # GET /visit
def visit(request: Request):                    # request.app = 이 앱
    # TODO 2: ① request.app.state.counter 를 1 늘려요
    #         ② {"count": 지금 값} 을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 3: ① with TestClient(app) as client: 로 켜요 (with 를 써야 lifespan 이 실행돼요)
#         ② 안에서 for 로 세 번 "/visit" 을 요청하고 응답의 "count" 를 출력해요

# ▶ 이렇게 나오면 성공
#   1
#   2
#   3
