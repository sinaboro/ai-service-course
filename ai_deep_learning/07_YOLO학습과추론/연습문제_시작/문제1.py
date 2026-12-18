# 문제 1. 학습한 models/best.pt 로 검증 사진 한 장을 conf=0.5 로 예측하고, 찾은 물체의 이름과 신뢰도를 신뢰도 높은 순서로 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
from ultralytics import YOLO  # YOLO 모델을 불러오는 클래스
from cvutil import imread
# TODO 1: (신뢰도, 클래스) 짝을 신뢰도 큰 순으로
#         (이름, 신뢰도) 목록으로 바꿔 출력

# ▶ 이렇게 나오면 성공
#   val_0003.jpg → [('bag', 0.95), ('bag', 0.88)]
