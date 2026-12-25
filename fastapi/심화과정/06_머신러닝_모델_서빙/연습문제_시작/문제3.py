# 문제 3. /predict의 응답에 advice(합격 확률이 0.5 미만이면 "공부 시간을 늘려 보세요", 아니면 "지금처럼!")를 추가한 새 앱을 만들어 보세요. (힌트: 기존 앱의 모델 클래스와 같은 방식으로 lifespan에서 불러오기)

# 시작 폴더에서 실행해도 되도록: 장 폴더(06_...)를 import 경로와 작업 폴더로 지정
import os                                        # 환경 변수 · 경로 같은 운영체제 기능
import sys                                       # 파이썬 실행 환경 (import 경로 sys.path 등)
CHAPTER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CHAPTER)                      # model_core, ex01_serving_app 을 찾을 수 있게
os.chdir(CHAPTER)                                # "model/pass_model.npz" 같은 상대 경로가 맞도록

from contextlib import asynccontextmanager       # lifespan(켜질 때 · 꺼질 때 할 일)을 만드는 도구
import numpy as np                               # 넘파이 (관례적으로 np 라는 별명)
from fastapi import FastAPI, Request            # Request: app.state 를 꺼낼 때
from fastapi.testclient import TestClient        # 서버를 켜지 않고 코드로 요청을 보내는 도구
from pydantic import BaseModel, Field           # Field: 값 범위 검사
from model_core import PassModel                # 장 폴더의 모델 클래스

class Features(BaseModel):                      # 요청 본문 모양
    # TODO 1: ① 칸 세 개를 float 으로 적고 Field(ge=최소, le=최대) 로 범위를 정해요
    #         ② study_h 는 0 ~ 16, sleep_h 는 0 ~ 16, phone_h 는 0 ~ 24
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@asynccontextmanager                             # 아래 함수를 lifespan(시작 · 종료 할 일)으로
async def lifespan(app: FastAPI):               # 앱이 켜질 때 할 일
    # TODO 2: ① PassModel.load("model/pass_model.npz") 로 불러온 모델을 app.state.model 에 담아요 (켜질 때 한 번만)
    #         ② 그다음 줄에 yield 를 써요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

app = FastAPI(lifespan=lifespan)                # lifespan 연결

@app.post("/predict")                           # POST /predict
def predict(f: Features, request: Request):     # 본문 + 요청 정보
    # TODO 3: ① request.app.state.model 의 predict_proba 에 np.array([[f.study_h, f.sleep_h, f.phone_h]]) 를 넣고 [0] 으로 확률을 꺼내 float() 으로 감싸요
    #         ② {"pass_probability": 소수 3자리 값, "advice": ...} 를 return 해요 (advice 는 확률이 0.5 미만인지에 따라 문제의 두 글 중 하나)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 4: ① with TestClient(app) as c: 로 켜요 (with 를 써야 모델이 불러와져요)
#         ② 공부 1 · 수면 8 · 휴대폰 5 인 학생을 "/predict" 로 보내 .json() 을 출력해요
#         ③ 공부 5 · 수면 7 · 휴대폰 1 인 학생도 보내 advice 가 달라지는지 확인해요

# ▶ 이렇게 나오면 성공
#   {'pass_probability': 0.014, 'advice': '공부 시간을 늘려 보세요'}
#   {'pass_probability': 1.0, 'advice': '지금처럼!'}
