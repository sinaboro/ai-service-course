# 문제 1. 1 ~ 10의 x에 대해 y = x²(제곱) 선 그래프를 그리고 제목 "제곱 그래프"를 붙여 images/q1_square.png로 저장하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

# TODO 1: 1 ~ 10 (11 은 빠져요)
#         x 의 각 값을 제곱
#         marker="o": 점마다 동그라미
#         그래프 제목
#         가로축 이름
#         세로축 이름
#         파일이 생겼으면 True

# ▶ 이렇게 나오면 성공
#   저장: True
