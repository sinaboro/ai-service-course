# 문제 1. model_core.PassModel을 직접 불러와(API 없이) 공부 3시간·수면 7시간·휴대폰 2시간인 학생의 합격 확률을 소수 3자리로 출력하세요.

# 시작 폴더에서 실행해도 되도록: 장 폴더(06_...)를 import 경로와 작업 폴더로 지정
import os                                        # 환경 변수 · 경로 같은 운영체제 기능
import sys                                       # 파이썬 실행 환경 (import 경로 sys.path 등)
CHAPTER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CHAPTER)                      # model_core, ex01_serving_app 을 찾을 수 있게
os.chdir(CHAPTER)                                # "model/pass_model.npz" 같은 상대 경로가 맞도록

import numpy as np                               # 넘파이 (관례적으로 np 라는 별명)
from model_core import PassModel

# TODO 1: ① PassModel.load("model/pass_model.npz") 로 모델을 불러와요
#         ② 학생 한 명도 2차원 배열로 만들어요: np.array([[공부, 수면, 휴대폰]]) (대괄호 두 겹)
#         ③ model.predict_proba(배열)[0] 으로 첫 번째 학생의 합격 확률을 꺼내요
#         ④ 확률은 :.3f 로, 모델 버전은 model.version 으로 출력해요

# ▶ 이렇게 나오면 성공
#   합격 확률: 0.932  (모델 버전 1.0.0)
