# 문제 2. 장바구니 API 를 만드세요. (메모장 API 와 같은 모양이에요)
#        POST /cart  {"item": "사과", "count": 3}  → 담기 (201)
#        GET  /cart                               → 담긴 목록과 전체 개수
#        DELETE /cart/{item}                      → 그 상품 빼기 (없으면 404)
# 실행: 이 폴더에서  uvicorn 문제2:app --reload  →  /docs 에서 시험
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()                                # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class CartIn(BaseModel):                        # 받을 본문 모양
    # TODO 1: ① item 은 str 이고 = Field(min_length=1) 로 빈 글자를 막아요
    #         ② count 는 int 이고 = Field(default=1, ge=1, le=99) 로 안 보내면 1, 1 ~ 99 만 받아요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

cart = {}                                      # 상품 이름 → 개수

@app.post("/cart", status_code=201)             # 담기 성공 = 201
def add_to_cart(c: CartIn):                     # 본문 → CartIn
    # TODO 2: ① cart.get(c.item, 0) 으로 이미 담긴 개수를 읽어(없으면 0) c.count 를 더해 다시 저장해요
    #         ② {"item": 상품 이름, "count": 지금 담긴 개수} 를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.get("/cart")                               # GET /cart
def show_cart():                                # 목록 보기
    # TODO 3: {"items": cart, "total_count": 전체 개수} 를 return 해요 (전체 개수는 sum(cart.values()))
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.delete("/cart/{item}")                     # {item} = 주소 속 상품 이름
def remove_from_cart(item: str):                # 뺄 상품
    # TODO 4: ① item 이 cart 에 없으면 raise HTTPException(status_code=404, detail="…없어요") 로 끝내요
    #         ② 있으면 del cart[item] 으로 빼고, {"message": "…을(를) 뺐어요"} 를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
