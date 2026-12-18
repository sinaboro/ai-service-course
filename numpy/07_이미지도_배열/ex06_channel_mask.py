# ex06_channel_mask.py : 색 채널 나누기 · 조건(마스크)으로 원하는 색의 픽셀만 고르기
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
from PIL import Image            # 사진 파일 읽기 · 저장

IMG = Path(__file__).parent / "images"
img = np.array(Image.open(IMG / "scene.png"))

# 채널 나누기: 마지막 축의 0 번 = 빨강, 1 번 = 초록, 2 번 = 파랑
r, g, b = img[:, :, 0], img[:, :, 1], img[:, :, 2]
print("채널 하나의 shape:", r.shape)
print("평균 R, G, B:", r.mean().round(1), g.mean().round(1), b.mean().round(1))

# 마스크: "잔디(초록이 가장 큰 칸)" 이면 True 인 2차원 불리언 배열
grass = (g > r) & (g > b)               # 조건 두 개는 & 와 괄호
print("잔디 픽셀 수:", grass.sum(), "/ 전체", grass.size)
print("잔디 비율:", (grass.mean() * 100).round(1), "%")

# 마스크로 바꾸기: 잔디 칸만 노란색으로 (가을 풍경)
autumn = img.copy()                     # 원본은 그대로 두고 복사본에서
autumn[grass] = [230, 180, 40]
Image.fromarray(autumn).save(IMG / "ex06_autumn.png")
print("저장:", "images/ex06_autumn.png")
