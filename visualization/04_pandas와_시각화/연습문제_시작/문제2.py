# 문제 2. 강남점의 카테고리별 월 매출을 선 그래프로 그리세요. (pivot_table 사용)

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)
# 이 파일은 연습문제_시작 폴더 안에 있어요 → 한 단계 위(장 폴더)의 data 폴더를 가리켜요
# (▶ 버튼 · 터미널 어디서 실행해도 CSV 를 찾을 수 있어요)
DATA = Path(__file__).parent.parent / "data"

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
# TODO 1: ① pd.read_csv 로 DATA / "store_sales.csv" 를 읽어요 (parse_dates=["date"] 로 날짜로 읽기)
#         ② store 가 "강남" 인 행만 골라, pivot_table 로 행 date, 열 category, 값 sales 인 표 g 를 만들어요
#         ③ g.plot(title="...") 으로 선 그래프를 그리고 결과를 ax 에 담아요 (열마다 선이 하나씩 그려져요)
#         ④ ax.figure.savefig(IMG / "q2_gangnam.png") 로 저장해요
#         ⑤ g.shape 를 출력해요

# ▶ 이렇게 나오면 성공
#   (12, 4)
