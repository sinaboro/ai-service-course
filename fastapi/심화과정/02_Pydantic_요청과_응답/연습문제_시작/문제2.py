# 문제 2. PredictRequest(값 3개짜리 features: list[float])를 받아 PredictResponse(total: float, label: str)로 응답하는 POST /predict를 만드세요. 합이 10 이상이면 label "high", 아니면 "low".

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구
from pydantic import BaseModel, Field

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class PredictRequest(BaseModel):                # 요청 모양
    # TODO 1: features: list[float] = Field(min_length=3, max_length=3) 으로 숫자를 정확히 3개만 받아요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

class PredictResponse(BaseModel):               # 응답 모양
    # TODO 2: 응답 칸 두 개를 적어요: total 은 float, label 은 str
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):               # 본문 → PredictRequest
    # TODO 3: ① sum() 으로 req.features 의 합을 구해요
    #         ② {"total": 합, "label": ...} 을 return 해요 (label 은 합이 10 이상이면 "high", 아니면 "low")
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 4: client.post("/predict", json={"features": [3, 4, 5]}) 로 요청을 보내고 .json() 을 출력해요

# ▶ 이렇게 나오면 성공
#   {'total': 12.0, 'label': 'high'}
