# ex02_color.py : 컬러 사진은 (세로, 가로, 3) 배열 — 칸마다 [빨강, 초록, 파랑] 세 숫자
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

IMG = Path(__file__).parent / "images"
IMG.mkdir(exist_ok=True)

# 세로 100, 가로 300, 색 3칸짜리 검정 도화지 (모두 0)
img = np.zeros((100, 300, 3), dtype=np.uint8)
img[:, :100] = [255, 0, 0]       # 왼쪽 100칸: 빨강 (R 만 255)
img[:, 100:200] = [0, 255, 0]    # 가운데: 초록
img[:, 200:] = [0, 0, 255]       # 오른쪽: 파랑

print("shape:", img.shape)               # (100, 300, 3)
print("왼쪽 위 픽셀:", img[0, 0])         # [255 0 0] → 빨강
print("가운데 픽셀:", img[50, 150])       # [0 255 0] → 초록
print("픽셀 수:", img.shape[0] * img.shape[1])

Image.fromarray(img).save(IMG / "ex02_rgb.png")
print("저장:", "images/ex02_rgb.png")
