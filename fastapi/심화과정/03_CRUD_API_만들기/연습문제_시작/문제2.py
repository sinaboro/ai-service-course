# 문제 2. 재고가 {"apple": 5}인 상점에서 POST /buy?item=apple&qty=8처럼 재고보다 많이 사면 400 과 "재고 부족" 메시지를 돌려주는 API를 만드세요.

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요
STOCK = {"apple": 5}                            # 상품: 재고 수량

@app.post("/buy")                               # POST /buy?item=..&qty=..
def buy(item: str, qty: int):                   # 쿼리 두 개
    # TODO 1: ① item 이 STOCK 에 없으면 raise HTTPException(404, "없는 상품")
    #         ② qty 가 남은 재고보다 많으면 raise HTTPException(400, "재고 부족 (남은 수량 …)") (f-string 으로 남은 수량을 넣어요)
    #         ③ 재고에서 qty 를 빼고 {"item": ..., "left": 남은 수량} 을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 2: ① client.post("/buy?item=apple&qty=3") 을 보내 상태 코드와 내용을 출력해요 (200, 2개 남음)
#         ② qty=8 로 한 번 더 보내 상태 코드와 내용을 출력해요 (400)

# ▶ 이렇게 나오면 성공
#   200 {'item': 'apple', 'left': 2}
#   400 {'detail': '재고 부족 (남은 수량 2)'}
