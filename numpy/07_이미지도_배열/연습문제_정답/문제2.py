# 문제 2. 아래쪽 잔디 부분(세로 150줄부터 끝까지)만 잘라서 결과_문제2.png 로 저장하고 shape 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

grass = img[150:, :]             # 세로 150 부터 끝까지, 가로는 전부
print("잘라낸 shape:", grass.shape)
Image.fromarray(grass).save(OUT / "결과_문제2.png")   # 배열 → 사진 파일
print("저장 완료")
