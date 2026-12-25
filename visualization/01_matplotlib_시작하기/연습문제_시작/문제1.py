# 문제 1. 1 ~ 10의 x에 대해 y = x²(제곱) 선 그래프를 그리고 제목 "제곱 그래프"를 붙여 images/q1_square.png로 저장하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

# TODO 1: ① range 로 1 ~ 10 리스트 x 를 만들고, 컴프리헨션으로 각 값을 제곱한 리스트 y 를 만들어요
#         ② plt.plot(x, y, marker="o") 로 점이 있는 선 그래프를 그려요
#         ③ plt.title() 로 제목을, plt.xlabel() · plt.ylabel() 로 축 이름을 붙여요
#         ④ plt.savefig(IMG / "q1_square.png", dpi=100, bbox_inches="tight") 로 저장해요
#         ⑤ (IMG / "q1_square.png").exists() 로 파일이 생겼는지 "저장:" 과 함께 출력해요

# ▶ 이렇게 나오면 성공
#   저장: True
