# ex05_bright_gray.py : 밝게 하기(넘침 주의 → clip) · 흑백 만들기(세 색의 평균)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

IMG = Path(__file__).parent / "images"
img = np.array(Image.open(IMG / "scene.png"))

# ⚠ uint8 은 0 ~ 255 만 담아요. 넘치면 0 부터 다시 세요 (250 + 10 → 4)
a = np.array([250], dtype=np.uint8)
print("uint8 넘침:", a + 10)

# 해결: 큰 정수(int)로 바꿔 계산 → clip 으로 0 ~ 255 안에 가두기 → 다시 uint8
bright = np.clip(img.astype(int) + 60, 0, 255).astype(np.uint8)
print("밝기 평균:", img.mean().round(1), "→", bright.mean().round(1))
Image.fromarray(bright).save(IMG / "ex05_bright.png")

# 흑백: 칸마다 R · G · B 세 값의 평균. axis=2 → 마지막 축(색) 방향으로 모아요
gray = img.mean(axis=2).astype(np.uint8)
print("흑백 shape:", gray.shape)          # 색 축이 사라져서 2차원
Image.fromarray(gray).save(IMG / "ex05_gray.png")
print("저장:", "images/ex05_bright.png, ex05_gray.png")
