# 문제 2. 상품 이름(name)과 가격(price, 0 보다 큼), 할인율(discount, 0 ~ 50, 기본값 0)을 받아
#        할인된 가격을 돌려주는 POST /sale 을 만드세요.
#        예) {"name": "운동화", "price": 50000, "discount": 20} → {"name": "운동화", "sale_price": 40000}
# 실행: 이 폴더에서  uvicorn 문제2:app --reload  →  /docs 에서 시험
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()                                    # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class Item(BaseModel):                          # 받을 본문 모양
    # TODO 1: ① name 은 str 로 적어요
    #         ② price 는 int 이고 = Field(gt=0) 으로 0 보다 큰 수만 받아요 (gt 는 초과라서 0 은 안 돼요)
    #         ③ discount 는 int 이고 = Field(default=0, ge=0, le=50) 으로 안 보내면 0, 0 ~ 50 만 받아요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.post("/sale")                              # POST /sale
def sale(item: Item):                           # 본문 → Item
    # TODO 2: ① 할인된 가격을 계산해요: 가격 × (100 - 할인율) // 100 (// 는 소수점을 버리는 나눗셈)
    #         ② {"name": ..., "sale_price": 할인된 가격} 을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
