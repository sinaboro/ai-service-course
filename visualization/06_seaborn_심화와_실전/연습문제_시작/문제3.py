# 문제 3. data/students_life.csv로 catplot(kind="bar")을 이용해 학년(col)별 동아리 평균 점수를 칸으로 나눠 그리세요.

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
# TODO 1: ① sns.catplot(data=df, x="club", y="score", col="grade", kind="bar") 로 학년마다 칸을 나눠 그리고 g 에 담아요 (errorbar=None 은 오차 막대 빼기, col_order=[학년 목록] 은 칸 순서)
#         ② g.set_titles("{col_name}") 으로 칸 제목을 학년 이름만 남겨요
#         ③ g.savefig(IMG / "q3_grade_club.png") 로 저장해요
#         ④ groupby(["grade", "club"]) 로 score 평균을 구해 .round(1).unstack() 으로 표처럼 출력해요 (unstack 은 club 을 열로 펼치기)

# ▶ 이렇게 나오면 성공
#   club     없음    운동    음악    코딩
#   grade                        
#   1학년    67.3  67.7  61.7  62.5
#   2학년    66.8  68.7  61.6  61.8
#   3학년    63.5  63.5  57.0  57.8
