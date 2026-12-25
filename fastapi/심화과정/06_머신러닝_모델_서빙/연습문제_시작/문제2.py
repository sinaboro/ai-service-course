# 문제 2. ex01_serving_app의 /predict/batch에 공부 시간 0, 2, 4, 6시간(수면 7, 휴대폰 2)인 4명을 보내, 공부 시간과 합격 확률을 표처럼 출력하세요.

# 시작 폴더에서 실행해도 되도록: 장 폴더(06_...)를 import 경로와 작업 폴더로 지정
import os                                        # 환경 변수 · 경로 같은 운영체제 기능
import sys                                       # 파이썬 실행 환경 (import 경로 sys.path 등)
CHAPTER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CHAPTER)                      # model_core, ex01_serving_app 을 찾을 수 있게
os.chdir(CHAPTER)                                # "model/pass_model.npz" 같은 상대 경로가 맞도록

from fastapi.testclient import TestClient        # 서버를 켜지 않고 코드로 요청을 보내는 도구
from ex01_serving_app import app                # 이미 만든 서빙 앱 가져오기

hours = [0, 2, 4, 6]                            # 공부 시간 4가지
# TODO 1: ① with TestClient(app) as client: 로 켜요 (with 를 써야 모델이 불러와져요)
#         ② 보낼 본문 {"students": [{"study_h": ..., "sleep_h": 7, "phone_h": 2}, …]} 을 hours 로 컴프리헨션을 써서 만들어요
#         ③ client.post("/predict/batch", json=본문).json()["predictions"] 로 예측 목록을 받아요
#         ④ for 와 zip 으로 공부 시간과 예측을 한 쌍씩 꺼내 "pass_probability"(:.1%)와 "label" 을 출력해요

# ▶ 이렇게 나오면 성공
#   공부 0시간 → 1.1% (불합격)
#   공부 2시간 → 56.6% (합격)
#   공부 4시간 → 99.3% (합격)
#   공부 6시간 → 100.0% (합격)
