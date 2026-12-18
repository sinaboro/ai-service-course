# 문제 2. zidane.jpg(ultralytics ASSETS)를 읽어 모양(shape)과 가운데 픽셀 값을 출력하세요.

import cv2  # OpenCV: 영상 처리 도구
from ultralytics.utils import ASSETS
img = cv2.imread(str(ASSETS / "zidane.jpg"))
# TODO 1: shape = (높이, 너비, 채널) → 앞 두 개
#         (높이, 너비, 3)
#         // = 몫 → 가운데 [행, 열]

# ▶ 이렇게 나오면 성공
#   모양: (720, 1280, 3)
#   가운데 픽셀 (B, G, R): [ 45  71 101]
