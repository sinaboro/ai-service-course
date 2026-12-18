# 문제 1. Review(BaseModel): product: str, stars: int(1 ~ 5), comment: str(최대 50자)를 정의하고 POST /reviews가 {"product": ..., "stars": ...}를 돌려주게 하세요. stars=7을 보내 상태 코드를 확인하세요.

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구
from pydantic import BaseModel, Field

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class Review(BaseModel):                        # 요청 본문(JSON)의 모양
    # TODO 1: 상품 이름 (꼭 필요)
    #         ge=1, le=5: 1 이상 5 이하
    #         안 보내면 "", 최대 50자
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.post("/reviews")                           # POST /reviews
def create_review(r: Review):                   # 본문이 Review 모양인지 자동 검사
    # TODO 2: 필요한 두 칸만 돌려주기
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 3: 200 과 응답 내용

# ▶ 이렇게 나오면 성공
#   200 {'product': '마우스', 'stars': 5}
#   422
