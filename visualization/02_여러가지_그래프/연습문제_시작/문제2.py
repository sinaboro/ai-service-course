# 문제 2. seed=7로 평균 170, 표준편차 6인 키 데이터 500개를 만들어 히스토그램(bins=20)을 그리세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
rng = np.random.default_rng(seed=7)             # seed 를 정하면 매번 같은 난수
# TODO 1: ① rng.normal(평균, 표준편차, 개수) 로 키 데이터 heights 를 만들어요
#         ② fig, ax = plt.subplots() 로 도화지와 그래프 칸을 만들어요
#         ③ ax.hist(heights, bins=20, edgecolor="white") 로 히스토그램을 그려요 (edgecolor 는 막대 테두리 색)
#         ④ ax.set_title() 로 제목, ax.set_xlabel() 로 가로축 이름을 붙여요
#         ⑤ fig.savefig(IMG / "q2_height_hist.png") 로 저장하고, 평균 키를 f-string 의 :.1f 로 출력해요

# ▶ 이렇게 나오면 성공
#   평균 키: 169.2cm
