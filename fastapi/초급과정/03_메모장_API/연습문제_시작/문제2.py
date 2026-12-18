# 문제 2. 장바구니 API 를 만드세요. (메모장 API 와 같은 모양이에요)
#        POST /cart  {"item": "사과", "count": 3}  → 담기 (201)
#        GET  /cart                               → 담긴 목록과 전체 개수
#        DELETE /cart/{item}                      → 그 상품 빼기 (없으면 404)
# 실행: 이 폴더에서  uvicorn 문제2:app --reload  →  /docs 에서 시험
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()                                # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class CartIn(BaseModel):                        # 받을 본문 모양
    # TODO 1: 1글자 이상
    #         안 주면 1, 1 ~ 99
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

cart = {}                                      # 상품 이름 → 개수

@app.post("/cart", status_code=201)             # 담기 성공 = 201
def add_to_cart(c: CartIn):                     # 본문 → CartIn
    # TODO 2: 이미 있으면 개수를 더해요
    #         담긴 개수
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.get("/cart")                               # GET /cart
def show_cart():                                # 목록 보기
    # TODO 3: 목록과 전체 개수
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.delete("/cart/{item}")                     # {item} = 주소 속 상품 이름
def remove_from_cart(item: str):                # 뺄 상품
    # TODO 4: 없으면
    #         사전에서 빼기
    #         완료 메시지
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
