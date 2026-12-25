# 문제 5. [도전] 컬러 포인트 사진: 해(빨강 > 200 이고 초록 < 150 인 픽셀)만 컬러로 남기고 나머지는 흑백으로 바꿔 결과_문제5.png 로 저장하세요. 해 픽셀 수도 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

# TODO 1: ① img[:, :, 0] 은 빨강, img[:, :, 1] 은 초록이에요 → r, g 에 담아요
#         ② (r > 200) & (g < 150) 으로 해 자리만 True 인 배열을 만들어요 (조건마다 괄호)
#         ③ .sum() 으로 해 픽셀 수를 세어 출력해요

# TODO 2: ① img.mean(axis=2) 로 세 색을 평균 내 흑백을 만들고 .astype(np.uint8) 로 바꿔요
#         ② np.dstack([흑백, 흑백, 흑백]) 으로 3겹을 쌓아 컬러 사진과 같은 모양으로 만들어요

# TODO 3: ① 3겹 흑백을 .copy() 해서 result 를 만들어요
#         ② 해 자리(True)에만 원본 색을 넣어요: result[조건] = img[조건]
#         ③ Image.fromarray(...).save(OUT / "결과_문제5.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   해 픽셀 수: 1961
#   저장 완료
