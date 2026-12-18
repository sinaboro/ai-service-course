# 문제 2. 요일별 걸음 수 월 8000, 화 12000, 수 6500, 목 10000, 금 9000을 선 그래프로 그리고, 목표 10000보를 빨간 점선 가로선으로 표시하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

days = ["월", "화", "수", "목", "금"]           # 가로축 (요일)
steps = [8000, 12000, 6500, 10000, 9000]        # 세로축 (걸음 수)
# TODO 1: 도화지(fig)와 그래프 칸(ax)
#         label: 범례에 쓸 이름
#         axhline: 가로선 (빨간 점선)
#         그래프 제목
#         label 들을 범례로 표시
#         그림 파일로 저장
#         여기까지 오면 저장 성공

# ▶ 이렇게 나오면 성공
#   저장 완료
