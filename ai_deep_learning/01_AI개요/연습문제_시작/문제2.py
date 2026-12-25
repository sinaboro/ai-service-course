# 문제 2. zidane.jpg(ultralytics ASSETS)를 읽어 모양(shape)과 가운데 픽셀 값을 출력하세요.

import cv2  # OpenCV: 영상 처리 도구
from ultralytics.utils import ASSETS
img = cv2.imread(str(ASSETS / "zidane.jpg"))
# TODO 1: ① img.shape 의 앞 두 값(높이, 너비)을 h, w 에 담아요
#         ② "모양:" 과 함께 img.shape 를 출력해요
#         ③ 가운데 위치는 높이와 너비를 2로 나눈 몫(//)이에요 → img[세로, 가로] 로 픽셀 값을 꺼내 출력해요 (OpenCV 는 B, G, R 순서)

# ▶ 이렇게 나오면 성공
#   모양: (720, 1280, 3)
#   가운데 픽셀 (B, G, R): [ 45  71 101]
