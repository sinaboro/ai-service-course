# 문제 2. 상품 이름(name)과 가격(price, 0 보다 큼), 할인율(discount, 0 ~ 50, 기본값 0)을 받아
#        할인된 가격을 돌려주는 POST /sale 을 만드세요.
#        예) {"name": "운동화", "price": 50000, "discount": 20} → {"name": "운동화", "sale_price": 40000}
# 실행: 이 폴더에서  uvicorn 문제2:app --reload  →  /docs 에서 시험
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()                                    # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class Item(BaseModel):                          # 받을 본문 모양
    # TODO 1: 상품 이름
    #         gt: 0 보다 커야 해요 (0 은 안 돼요)
    #         0 ~ 50 %
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.post("/sale")                              # POST /sale
def sale(item: Item):                           # 본문 → Item
    # TODO 2: // : 소수점 버린 나눗셈
    #         할인된 가격 돌려주기
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
