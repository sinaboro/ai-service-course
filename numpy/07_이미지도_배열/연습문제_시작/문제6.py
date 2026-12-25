# 문제 6. [도전] 원본 · 좌우 뒤집기 · 밝게(+60, clip) · 흑백(3겹) 사진 4장을 np.stack 으로 묶어 (4, 200, 300, 3) 배열을 만들고 shape 를 출력하세요. 그리고 4장을 2 × 2 격자로 붙여 결과_문제6.png 로 저장하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

# scene.png 는 예제 폴더의 images 에 있어요 (없으면 예제 ex03_make_scene.py 를 먼저 실행)
IMG = Path(__file__).parent.parent / "images"
OUT = Path(__file__).parent      # 결과 사진은 이 파일 옆에 저장

img = np.array(Image.open(IMG / "scene.png"))   # 사진 → (세로, 가로, 3) 배열

# TODO 1: ① 열을 거꾸로 꺼내 좌우로 뒤집은 사진을 만들어요
#         ② 밝은 사진: .astype(int) 로 바꾼 뒤 60 을 더하고, np.clip(값, 0, 255) 로 넘침을 막고, .astype(np.uint8) 로 되돌려요
#         ③ 흑백 사진: .mean(axis=2) 로 평균 → .astype(np.uint8) → np.dstack 으로 3겹

# TODO 2: ① np.stack([원본, 좌우 뒤집기, 밝게, 흑백]) 으로 네 장을 묶어 batch 를 만들어요 (맨 앞에 장 수 4 가 생겨요)
#         ② "batch shape:" 와 함께 batch.shape 를 출력해요 (딥러닝은 사진 여러 장을 이 모양으로 받아요)

# TODO 3: ① np.hstack 으로 윗줄(원본
#         ② 좌우 뒤집기)과 아랫줄(밝게
#         ③ 흑백)을 만들어요
#         ④ np.vstack 으로 두 줄을 위아래로 붙이고 "grid shape:" 와 모양을 출력해요
#         ⑤ Image.fromarray(...).save(OUT / "결과_문제6.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   batch shape: (4, 200, 300, 3)
#   grid shape: (400, 600, 3)
#   저장 완료
