# 문제 2. ex06_color_detect.py 를 바꿔 흰색 비닐봉지를 찾아 보세요. (힌트: 흰색은 HSV 에서 S 가 낮고 V 가 높아요. [0, 0, 220] ~ [179, 40, 255])

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import cv2  # OpenCV: 영상 처리 도구
import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
from cvutil import imread                       # 한글 경로도 되는 읽기 함수

import os  # 운영체제 기능 (폴더 옮기기)
os.chdir(Path(__file__).parent.parent)  # samples 폴더 가 있는 장 폴더로 이동 → 어디서 실행해도 같아요

img = imread(Path("samples/beach_01.png"))      # 해변 사진
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)      # BGR → HSV (색을 고르기 쉬워요)
mask = cv2.inRange(hsv, np.array([0, 0, 220]), np.array([179, 40, 255]))
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# 윤곽선마다 감싸는 상자(x, y, w, h)를 구하되, 면적 100 이상인 것만 (작은 점 같은 잡음 버리기)
big = [cv2.boundingRect(c) for c in contours if cv2.contourArea(c) >= 100]
print("흰 물체 수:", len(big))
for b in big:
    print("상자 (x, y, w, h):", b)              # 상자 하나씩 출력
