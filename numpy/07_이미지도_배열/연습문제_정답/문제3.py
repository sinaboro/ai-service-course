# 문제 3. 호수에 비친 풍경처럼, 원본 아래에 위아래로 뒤집은 사진을 붙여서 결과_문제3.png 로 저장하고 shape 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

flipped = img[::-1]                    # 행 순서를 거꾸로 = 위아래 뒤집기
lake = np.vstack([img, flipped])       # 위아래로 붙이기 (가로 길이가 같아야 해요)
print("shape:", lake.shape)            # 세로가 두 배
Image.fromarray(lake).save(OUT / "결과_문제3.png")
print("저장 완료")
