# 문제 2. 점심/저녁(time)별 팁 분포를 boxplot으로 그리고, 흡연 여부(smoker)를 hue로 나누세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
import seaborn as sns  # 시본: 통계 그래프 도구 (관례적으로 sns)
sns.set_theme(style="whitegrid")
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)
# 이 파일은 연습문제_시작 폴더 안에 있어요 → 한 단계 위(장 폴더)의 data 폴더를 가리켜요
# (▶ 버튼 · 터미널 어디서 실행해도 CSV 를 찾을 수 있어요)
DATA = Path(__file__).parent.parent / "data"
tips = pd.read_csv(DATA / "tips.csv")

# TODO 1: ① sns.boxplot(data=tips, x=..., y=..., hue=...) 에 가로 time, 세로 tip, 색 구분 smoker 를 넣어 그리고 ax 에 담아요
#         ② ax.set_title() 로 제목을 붙이고 ax.figure.savefig(IMG / "q2_time_box.png") 로 저장해요
#         ③ groupby(["time", "smoker"]) 로 tip 의 중앙값 .median() 을 구해 .round(2).to_dict() 로 출력해요 (상자 가운데 선의 값이에요)

# ▶ 이렇게 나오면 성공
#   {('Dinner', 'No'): 3.0, ('Dinner', 'Yes'): 3.0, ('Lunch', 'No'): 2.18, ('Lunch', 'Yes'): 2.5}
