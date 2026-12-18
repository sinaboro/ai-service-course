# 문제 5. [도전] 컬러 포인트 사진: 해(빨강 > 200 이고 초록 < 150 인 픽셀)만 컬러로 남기고 나머지는 흑백으로 바꿔 결과_문제5.png 로 저장하세요. 해 픽셀 수도 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

r, g = img[:, :, 0], img[:, :, 1]
sun = (r > 200) & (g < 150)               # 해 자리만 True 인 마스크 (200, 300)
print("해 픽셀 수:", sun.sum())

gray = img.mean(axis=2).astype(np.uint8)  # 흑백 (200, 300) — 색 축이 없어요
gray3 = np.dstack([gray, gray, gray])     # 같은 값을 3겹으로 쌓아 (200, 300, 3) 컬러 모양으로

result = gray3.copy()
result[sun] = img[sun]                    # 해 자리만 원본 색을 다시 넣어요
Image.fromarray(result).save(OUT / "결과_문제5.png")
print("저장 완료")
