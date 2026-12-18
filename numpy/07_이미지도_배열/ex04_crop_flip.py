# ex04_crop_flip.py : 사진 읽기 → 슬라이싱으로 자르기 · 뒤집기 → 나란히 붙여 저장
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

IMG = Path(__file__).parent / "images"

# 사진 → 배열: np.array(Image.open(...)) 한 줄이면 돼요 (scene.png 는 ex03 이 만들어요)
img = np.array(Image.open(IMG / "scene.png"))
print("원본:", img.shape, img.dtype)

# 자르기(crop) = 2차원 슬라이싱 [세로 범위, 가로 범위]. 해 주변만 잘라요
crop = img[10:100, 180:290]
print("자른 사진:", crop.shape)
Image.fromarray(crop).save(IMG / "ex04_crop.png")

# 뒤집기: 열 순서를 거꾸로 = 좌우, 행 순서를 거꾸로 = 위아래
mirror = img[:, ::-1]
upside = img[::-1]

# 원본 · 좌우 뒤집기를 옆으로 붙이기 (세로 길이가 같아야 해요)
both = np.hstack([img, mirror])
print("나란히:", both.shape)
Image.fromarray(both).save(IMG / "ex04_mirror.png")
Image.fromarray(upside).save(IMG / "ex04_upside.png")
print("저장:", "images/ex04_crop.png, ex04_mirror.png, ex04_upside.png")
