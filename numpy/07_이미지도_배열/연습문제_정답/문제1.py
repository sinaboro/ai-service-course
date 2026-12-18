# 문제 1. images/scene.png 를 읽어 shape, dtype, 전체 픽셀 수, 세로 100 · 가로 50 위치의 픽셀 값을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

print("shape:", img.shape)                      # (세로, 가로, 색 3칸)
print("dtype:", img.dtype)                      # uint8: 0 ~ 255
print("픽셀 수:", img.shape[0] * img.shape[1])  # 세로 × 가로 (색 칸은 빼고)
print("(100, 50) 픽셀:", img[100, 50])          # [세로, 가로] → [R G B] 세 숫자
