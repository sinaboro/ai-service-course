# 문제 1. samples/beach_02.png 를 읽어 왼쪽 위 1/4 만 잘라 2배로 키우고 images/q1_zoom.png 로 저장한 뒤 모양을 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import cv2  # OpenCV: 영상 처리 도구
from cvutil import imread, imwrite

import os  # 운영체제 기능 (폴더 옮기기)
os.chdir(Path(__file__).parent.parent)  # samples · images 폴더 가 있는 장 폴더로 이동 → 어디서 실행해도 같아요

img = imread(Path("samples/beach_02.png"))      # 한글 경로도 되는 읽기 함수
h, w = img.shape[:2]                            # 높이, 너비
part = img[:h // 2, :w // 2]                    # 위 절반 · 왼쪽 절반 = 1/4
big = cv2.resize(part, (part.shape[1] * 2, part.shape[0] * 2))   # resize 는 (너비, 높이) 순서
imwrite(Path("images/q1_zoom.png"), big)        # 한글 경로도 되는 저장 함수
print("잘라 낸 모양:", part.shape, "→ 키운 모양:", big.shape)   # (높이, 너비, 채널)
