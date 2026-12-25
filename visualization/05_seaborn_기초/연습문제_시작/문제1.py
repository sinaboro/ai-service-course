# 문제 1. tips 데이터에서 인원(size)별 손님 수를 countplot으로 그리고 막대 위에 개수를 표시하세요.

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

# TODO 1: ① sns.countplot(data=tips, x="size") 로 인원별 손님 수를 그리고 결과를 ax 에 담아요
#         ② ax.bar_label(ax.containers[0]) 으로 막대 위에 개수를 써요
#         ③ ax.set_title() 로 제목을 붙이고 ax.figure.savefig(IMG / "q1_size_count.png") 로 저장해요
#         ④ size 열의 .value_counts().sort_index().tolist() 를 출력해 막대의 숫자와 같은지 확인해요

# ▶ 이렇게 나오면 성공
#   [4, 156, 38, 37, 5, 4]
