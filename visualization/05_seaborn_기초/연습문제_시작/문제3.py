# 문제 3. 요일별 계산 금액 합계를 barplot으로 그리세요. (힌트: estimator="sum", errorbar=None)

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

order = ["Thur", "Fri", "Sat", "Sun"]
# TODO 1: ① sns.barplot(data=tips, x="day", y="total_bill", order=order) 에 힌트의 estimator="sum", errorbar=None 을 더해 그리고 ax 에 담아요 (estimator 를 안 쓰면 합계가 아니라 평균이 그려져요)
#         ② ax.bar_label(ax.containers[0], fmt="%.0f") 로 막대 위에 값을 소수점 없이 써요
#         ③ ax.set_title() 로 제목을 붙이고 ax.figure.savefig(IMG / "q3_day_sum.png") 로 저장해요
#         ④ groupby("day") 로 total_bill 합계를 구해 .reindex(order).round(0).tolist() 로 출력해요 (reindex 는 요일 순서 맞추기)

# ▶ 이렇게 나오면 성공
#   [1096.0, 326.0, 1778.0, 1627.0]
