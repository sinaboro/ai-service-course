# 문제 3. 호수에 비친 풍경처럼, 원본 아래에 위아래로 뒤집은 사진을 붙여서 결과_문제3.png 로 저장하고 shape 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

# TODO 1: ① 행 순서를 거꾸로 꺼내 위아래로 뒤집은 사진을 만들어요
#         ② np.vstack([원본, 뒤집은 사진]) 으로 위아래로 붙여요
#         ③ "shape:" 와 함께 모양을 출력해요 (세로가 두 배)
#         ④ Image.fromarray(...).save(OUT / "결과_문제3.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   shape: (400, 300, 3)
#   저장 완료
