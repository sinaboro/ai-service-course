# 문제 1. tests/test_api.py에 "/predict 응답에 pass_probability, label, model_version 세 키가 모두 있는지" 검사하는 테스트 함수를 추가한다고 생각하고, 같은 내용을 아래처럼 TestClient로 직접 확인해 보세요.

# 시작 폴더(연습문제_시작)에서 실행해도 되도록, 경로를 이 파일 기준으로 만들어요
import os                                                    # 환경 변수 · 경로 같은 운영체제 기능
import sys                                                   # 파이썬 실행 환경 (import 경로 sys.path 등)
from pathlib import Path                                     # 파일 · 폴더 경로를 다루는 도구
PROJECT = Path(__file__).parent.parent / "serving_project"   # 07 장 폴더 안의 serving_project
sys.path.insert(0, str(PROJECT))                  # "from app.main import ..." 가 app 폴더를 찾을 수 있게
os.environ["MODEL_PATH"] = str(PROJECT / "model" / "pass_model.npz")   # 앱을 불러오기 "전에" 설정

from fastapi.testclient import TestClient                    # 서버를 켜지 않고 코드로 요청을 보내는 도구
from app.main import create_app                 # 앱을 만드는 함수

# TODO 1: ① with TestClient(create_app()) as client: 로 켜요 (with 를 써야 모델이 불러와져요)
#         ② client.post("/predict", json={"study_h": 3, "sleep_h": 7, "phone_h": 2}).json() 을 body 에 담아요
#         ③ {키 세 개} <= set(body) 로 세 키가 모두 들어 있는지 확인해 "키 확인:" 과 함께 출력해요 (<= 는 "모두 포함되나요?")
#         ④ sorted(body) 로 키 이름만 정렬해 출력해요

# ▶ 이렇게 나오면 성공
#   키 확인: True
#   ['label', 'model_version', 'pass_probability']
