# 문제 2. data/students_life.csv로 수면 시간(sleep_h)과 점수(score) 의 regplot을 그리고 상관계수를 출력하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
import seaborn as sns  # 시본: 통계 그래프 도구 (관례적으로 sns)
sns.set_theme(style="whitegrid")                # 회색 격자 배경 테마
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)
# 이 파일은 연습문제_시작 폴더 안에 있어요 → 한 단계 위(장 폴더)의 data 폴더를 가리켜요
# (▶ 버튼 · 터미널 어디서 실행해도 CSV 를 찾을 수 있어요)
DATA = Path(__file__).parent.parent / "data"
tips = pd.read_csv(DATA / "tips.csv")

df = pd.read_csv(DATA / "students_life.csv")
# TODO 1: ① sns.regplot(data=df, x="sleep_h", y="score") 로 점과 추세선을 그리고 ax 에 담아요 (scatter_kws={"alpha": 0.4} 를 더하면 겹친 점이 잘 보여요)
#         ② ax.set_title() 로 제목을 붙이고 ax.figure.savefig(IMG / "q2_sleep_score.png") 로 저장해요
#         ③ 두 열의 상관계수를 열1.corr(열2) 로 구해 소수 2자리로 "상관계수:" 와 함께 출력해요

# ▶ 이렇게 나오면 성공
#   상관계수: -0.66
