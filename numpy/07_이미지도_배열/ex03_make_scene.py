# ex03_make_scene.py : 연습용 풍경 사진 만들기 (하늘 · 해 · 잔디) → images/scene.png
#   다음 예제와 연습문제가 이 사진을 써요. 먼저 한 번 실행하세요.
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

IMG = Path(__file__).parent / "images"
IMG.mkdir(exist_ok=True)

H, W = 200, 300                  # 세로 200, 가로 300
img = np.zeros((H, W, 3), dtype=np.uint8)

# 1) 하늘: 위는 진한 파랑 → 아래로 갈수록 밝게 (줄마다 색을 조금씩 바꿔요)
for y in range(150):
    img[y, :] = [80 + y // 2, 140 + y // 3, 255]

# 2) 잔디: 아래 50줄은 초록
img[150:, :] = [60, 170, 70]

# 3) 해: 중심 (50, 230), 반지름 25 안쪽 칸을 빨강 · 주황으로
yy, xx = np.mgrid[0:H, 0:W]      # 칸마다 (세로 번호, 가로 번호) 가 담긴 배열 두 개
sun = (yy - 50) ** 2 + (xx - 230) ** 2 <= 25 ** 2   # 원 안이면 True
img[sun] = [250, 90, 40]

Image.fromarray(img).save(IMG / "scene.png")
print("shape:", img.shape, "dtype:", img.dtype)
print("해 픽셀 수:", sun.sum())
print("저장:", "images/scene.png")
