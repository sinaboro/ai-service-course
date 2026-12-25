# 문제 3. 광고비 [1, 2, 3, 4, 5, 6](백만 원)와 매출 [12, 15, 21, 24, 30, 31](백만 원)의 산점도를 그리고, 각 점 옆에 매출 값을 표시하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

ad = [1, 2, 3, 4, 5, 6]                         # 가로축 (광고비)
sales = [12, 15, 21, 24, 30, 31]                # 세로축 (매출)
# TODO 1: ① fig, ax = plt.subplots() 로 도화지(fig)와 그래프 칸(ax)을 만들어요
#         ② ax.scatter(ad, sales, s=80) 으로 산점도를 그려요 (s 는 점 크기)
#         ③ for 와 zip 으로 광고비와 매출을 한 쌍씩 꺼내, ax.text(가로 위치, 세로 위치, 글자) 로 점 옆에 매출 값을 써요 (가로에 0.1 을 더하면 점과 안 겹쳐요)
#         ④ ax.set_xlabel(), ax.set_ylabel(), ax.set_title() 로 축 이름과 제목을 붙여요
#         ⑤ fig.savefig(IMG / "q3_ad_scatter.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   저장 완료
