# ex01_pixel_art.py : 흑백 사진은 "밝기 숫자가 담긴 2차원 배열" — 숫자로 웃는 얼굴 그리기
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장 (pip install pillow)

IMG = Path(__file__).parent / "images"   # 결과 사진을 저장할 폴더 (이 파일 옆 images)
IMG.mkdir(exist_ok=True)                 # 폴더가 없으면 만들어요

# 0 = 검정, 255 = 흰색. 8 × 8 칸에 웃는 얼굴
face = np.array([
    [255, 255, 255, 255, 255, 255, 255, 255],
    [255, 255,   0, 255, 255,   0, 255, 255],   # 두 눈
    [255, 255,   0, 255, 255,   0, 255, 255],
    [255, 255, 255, 255, 255, 255, 255, 255],
    [255,   0, 255, 255, 255, 255,   0, 255],   # 입 양 끝
    [255, 255,   0,   0,   0,   0, 255, 255],   # 입
    [255, 255, 255, 255, 255, 255, 255, 255],
    [255, 255, 255, 255, 255, 255, 255, 255],
], dtype=np.uint8)               # uint8: 0 ~ 255 정수 (사진이 쓰는 자료형)

print("shape:", face.shape)      # (세로 8, 가로 8)
print("dtype:", face.dtype)

# 배열 → 사진. 8 × 8 은 너무 작아서 칸마다 30배로 키워(NEAREST: 네모 그대로) 저장
Image.fromarray(face).resize((240, 240), Image.NEAREST).save(IMG / "ex01_face.png")
print("저장:", "images/ex01_face.png")
