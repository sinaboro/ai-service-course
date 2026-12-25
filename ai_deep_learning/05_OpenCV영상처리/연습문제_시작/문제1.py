# 문제 1. samples/beach_02.png 를 읽어 왼쪽 위 1/4 만 잘라 2배로 키우고 images/q1_zoom.png 로 저장한 뒤 모양을 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import cv2  # OpenCV: 영상 처리 도구
from cvutil import imread, imwrite

import os  # 운영체제 기능 (폴더 옮기기)
os.chdir(Path(__file__).parent.parent)  # samples · images 폴더가 있는 장 폴더로 이동 → 어디서 실행해도 같아요

img = imread(Path("samples/beach_02.png"))      # 한글 경로도 되는 읽기 함수
# TODO 1: ① img.shape 의 앞 두 값(높이, 너비)을 h, w 에 담아요
#         ② 슬라이싱 img[세로 범위, 가로 범위] 로 위쪽 절반 · 왼쪽 절반을 잘라 part 에 담아요 (절반은 // 2)
#         ③ cv2.resize(part, (너비 × 2, 높이 × 2)) 로 키워 big 에 담아요 (resize 는 너비가 먼저예요!)
#         ④ imwrite(Path("images/q1_zoom.png"), big) 로 저장해요 (한글 경로에서도 되는 함수)
#         ⑤ part.shape 와 big.shape 를 "잘라 낸 모양: … → 키운 모양: …" 으로 출력해요

# ▶ 이렇게 나오면 성공
#   잘라 낸 모양: (240, 240, 3) → 키운 모양: (480, 480, 3)
