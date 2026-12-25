# 문제 2. ex06_color_detect.py 를 바꿔 흰색 비닐봉지를 찾아 보세요. (힌트: 흰색은 HSV 에서 S 가 낮고 V 가 높아요. [0, 0, 220] ~ [179, 40, 255])

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import cv2  # OpenCV: 영상 처리 도구
import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
from cvutil import imread                       # 한글 경로도 되는 읽기 함수

import os  # 운영체제 기능 (폴더 옮기기)
os.chdir(Path(__file__).parent.parent)  # samples 폴더가 있는 장 폴더로 이동 → 어디서 실행해도 같아요

img = imread(Path("samples/beach_01.png"))      # 해변 사진
# TODO 1: ① cv2.cvtColor(img, cv2.COLOR_BGR2HSV) 로 색을 고르기 쉬운 HSV 로 바꿔요
#         ② cv2.inRange(hsv, 아래 값, 위 값) 으로 흰색만 남긴 mask 를 만들어요 (값은 문제의 힌트를 np.array 로 감싸요)
#         ③ cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) 로 작은 점(잡음)을 지워요
#         ④ contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) 로 윤곽선을 찾아요
#         ⑤ cv2.contourArea 로 면적이 100 이상인 윤곽선만 골라 cv2.boundingRect 로 상자 (x, y, w, h) 를 구해요
#         ⑥ 상자 개수를 출력하고, for 로 상자를 하나씩 출력해요

# ▶ 이렇게 나오면 성공
#   흰 물체 수: 1
#   상자 (x, y, w, h): (90, 90, 41, 39)
