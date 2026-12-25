# 문제 2. 아래쪽 잔디 부분(세로 150줄부터 끝까지)만 잘라서 결과_문제2.png 로 저장하고 shape 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

# TODO 1: ① 슬라이싱으로 세로는 150부터 끝까지, 가로는 전부 잘라 grass 에 담아요
#         ② "잘라낸 shape:" 와 함께 grass.shape 를 출력해요
#         ③ Image.fromarray(배열).save(OUT / "결과_문제2.png") 로 사진 파일로 저장해요
#         ④ "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   잘라낸 shape: (50, 300, 3)
#   저장 완료
