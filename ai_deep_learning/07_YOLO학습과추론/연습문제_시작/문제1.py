# 문제 1. 학습한 models/best.pt 로 검증 사진 한 장을 conf=0.5 로 예측하고, 찾은 물체의 이름과 신뢰도를 신뢰도 높은 순서로 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
from ultralytics import YOLO  # YOLO 모델을 불러오는 클래스
from cvutil import imread

import os  # 운영체제 기능 (폴더 옮기기)
os.chdir(Path(__file__).parent.parent)  # models · datasets 폴더가 있는 장 폴더로 이동 → 어디서 실행해도 같아요

# TODO 1: ① YOLO("models/best.pt") 로 학습한 모델을 불러와요 (파일이 없으면 ex02_train.py 를 먼저 실행)
#         ② Path("datasets/floats/images/val").glob("*.jpg") 를 sorted() 로 정렬해 4번째 사진(번호 3)을 골라요
#         ③ model.predict(imread(사진), conf=0.5, verbose=False)[0] 으로 예측 결과를 받아요
#         ④ 결과의 boxes.conf 와 boxes.cls 를 .tolist() 로 꺼내 zip 으로 짝짓고, sorted(..., reverse=True) 로 신뢰도가 높은 순으로 정렬해요
#         ⑤ model.names[클래스 번호] 로 이름을 찾아 "사진 이름 → [(이름, 신뢰도), …]" 모양으로 출력해요 (클래스 번호는 int 로, 신뢰도는 소수 2자리로)
#         ⑥ 신뢰도 숫자는 학습할 때마다 조금 다를 수 있어요

# ▶ 이렇게 나오면 성공
#   val_0003.jpg → [('bag', 0.95), ('bag', 0.88)]
