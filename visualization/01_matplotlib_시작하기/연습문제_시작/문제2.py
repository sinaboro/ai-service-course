# 문제 2. 요일별 걸음 수 월 8000, 화 12000, 수 6500, 목 10000, 금 9000을 선 그래프로 그리고, 목표 10000보를 빨간 점선 가로선으로 표시하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

days = ["월", "화", "수", "목", "금"]           # 가로축 (요일)
steps = [8000, 12000, 6500, 10000, 9000]        # 세로축 (걸음 수)
# TODO 1: ① fig, ax = plt.subplots() 로 도화지(fig)와 그래프 칸(ax)을 만들어요
#         ② ax.plot 으로 days 와 steps 의 선 그래프를 그려요 (label="걸음 수" 는 범례에 쓸 이름)
#         ③ ax.axhline(높이, color="red", linestyle="--", label="목표") 로 목표 10000 에 빨간 점선 가로선을 그어요
#         ④ ax.set_title() 로 제목, ax.legend() 로 범례를 붙여요
#         ⑤ fig.savefig(IMG / "q2_steps.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   저장 완료
