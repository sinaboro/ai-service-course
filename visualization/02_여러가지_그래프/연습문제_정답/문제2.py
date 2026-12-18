# 문제 2. seed=7로 평균 170, 표준편차 6인 키 데이터 500개를 만들어 히스토그램(bins=20)을 그리세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
rng = np.random.default_rng(seed=7)             # seed 를 정하면 매번 같은 난수
heights = rng.normal(170, 6, 500)               # 평균 170, 표준편차 6, 500개
fig, ax = plt.subplots(figsize=(7, 4))          # 도화지(fig)와 그래프 칸(ax)
ax.hist(heights, bins=20, edgecolor="white")    # bins=20: 구간 20개로 나눠 세기
ax.set_title("키 분포 (500명)")                 # 그래프 제목
ax.set_xlabel("키 (cm)")                        # 가로축 이름
fig.savefig(IMG / "q2_height_hist.png", dpi=100, bbox_inches="tight")   # 그림 파일로 저장
print(f"평균 키: {heights.mean():.1f}cm")       # :.1f = 소수 첫째 자리까지
