# 문제 1. 학습한 models/best.pt 로 검증 사진 한 장을 conf=0.5 로 예측하고, 찾은 물체의 이름과 신뢰도를 신뢰도 높은 순서로 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
from ultralytics import YOLO  # YOLO 모델을 불러오는 클래스
from cvutil import imread

import os  # 운영체제 기능 (폴더 옮기기)
os.chdir(Path(__file__).parent.parent)  # models · datasets 폴더 가 있는 장 폴더로 이동 → 어디서 실행해도 같아요

model = YOLO("models/best.pt")
p = sorted(Path("datasets/floats/images/val").glob("*.jpg"))[3]
r = model.predict(imread(p), conf=0.5, verbose=False)[0]
# (신뢰도, 클래스) 짝을 신뢰도 큰 순으로
pairs = sorted(zip(r.boxes.conf.tolist(), r.boxes.cls.tolist()), reverse=True)
# (이름, 신뢰도) 목록으로 바꿔 출력
print(p.name, "→", [(model.names[int(c)], round(s, 2)) for s, c in pairs])
