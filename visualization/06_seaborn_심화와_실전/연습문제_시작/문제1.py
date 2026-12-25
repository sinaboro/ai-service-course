# 문제 1. tips 데이터로 성별 × 흡연 여부별 평균 계산 금액 피벗 표를 만들어 히트맵(숫자 표시)으로 그리세요.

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

# TODO 1: ① tips.pivot_table 로 행 sex, 열 smoker, 값 total_bill 평균(aggfunc="mean")인 표 pt 를 만들어요
#         ② sns.heatmap(pt, annot=True, fmt=".1f") 로 히트맵을 그리고 ax 에 담아요 (annot=True 는 칸에 숫자 쓰기)
#         ③ ax.set_title() 로 제목을 붙이고 ax.figure.savefig(IMG / "q1_sex_smoker_heat.png") 로 저장해요
#         ④ pt 를 .round(1) 해서 출력해 표로도 확인해요

# ▶ 이렇게 나오면 성공
#   smoker    No   Yes
#   sex               
#   Female  18.1  18.0
#   Male    19.8  22.3
