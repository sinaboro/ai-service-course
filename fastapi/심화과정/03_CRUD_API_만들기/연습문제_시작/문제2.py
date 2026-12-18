# 문제 2. 재고가 {"apple": 5}인 상점에서 POST /buy?item=apple&qty=8처럼 재고보다 많이 사면 400 과 "재고 부족" 메시지를 돌려주는 API를 만드세요.

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요
STOCK = {"apple": 5}                            # 상품: 재고 수량

@app.post("/buy")                               # POST /buy?item=..&qty=..
def buy(item: str, qty: int):                   # 쿼리 두 개
    # TODO 1: 없는 상품이면
    #         404
    #         재고보다 많이 사면
    #         재고 줄이기
    #         남은 수량 알려 주기
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 2: 3개 → 200, 남은 2

# ▶ 이렇게 나오면 성공
#   200 {'item': 'apple', 'left': 2}
#   400 {'detail': '재고 부족 (남은 수량 2)'}
