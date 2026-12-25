# 문제 4. 사진을 절반 밝기(모든 값 × 0.5)로 어둡게 해서 결과_문제4.png 로 저장하고, 원본과 결과의 밝기 평균을 소수 1자리로 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

# TODO 1: ① img 에 0.5 를 곱하고 .astype(np.uint8) 로 바꿔 dark 에 담아요 (곱하면 실수가 되는데, 사진은 0 ~ 255 정수여야 저장돼요)
#         ② 원본과 dark 의 평균 .mean() 을 .round(1) 로 한 줄씩 출력해요
#         ③ Image.fromarray(...).save(OUT / "결과_문제4.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   원본 평균: 157.6
#   결과 평균: 78.6
#   저장 완료
