# 문제 6. [도전] 원본 · 좌우 뒤집기 · 밝게(+60, clip) · 흑백(3겹) 사진 4장을 np.stack 으로 묶어 (4, 200, 300, 3) 배열을 만들고 shape 를 출력하세요. 그리고 4장을 2 × 2 격자로 붙여 결과_문제6.png 로 저장하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

mirror = img[:, ::-1]                                          # 좌우 뒤집기
bright = np.clip(img.astype(int) + 60, 0, 255).astype(np.uint8)  # 밝게 (넘침 방지)
gray = img.mean(axis=2).astype(np.uint8)
gray3 = np.dstack([gray, gray, gray])                          # 흑백을 3겹으로

# stack: 같은 모양 배열들을 "새 축"으로 쌓아요 → 맨 앞에 장 수(4)가 생겨요
batch = np.stack([img, mirror, bright, gray3])
print("batch shape:", batch.shape)   # 딥러닝(CNN)은 사진 여러 장을 이 모양으로 받아요

top = np.hstack([batch[0], batch[1]])      # 윗줄: 원본 | 좌우 뒤집기
bottom = np.hstack([batch[2], batch[3]])   # 아랫줄: 밝게 | 흑백
grid = np.vstack([top, bottom])            # 두 줄을 위아래로
print("grid shape:", grid.shape)
Image.fromarray(grid).save(OUT / "결과_문제6.png")
print("저장 완료")
