# 문제 3. 광고비 [1, 2, 3, 4, 5, 6](백만 원)와 매출 [12, 15, 21, 24, 30, 31](백만 원)의 산점도를 그리고, 각 점 옆에 매출 값을 표시하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

ad = [1, 2, 3, 4, 5, 6]                         # 가로축 (광고비)
sales = [12, 15, 21, 24, 30, 31]                # 세로축 (매출)
fig, ax = plt.subplots(figsize=(6, 4))          # 도화지(fig)와 그래프 칸(ax)
ax.scatter(ad, sales, s=80, color="darkorange")   # s=80: 점 크기
for x, y in zip(ad, sales):  # 광고비와 매출을 짝지어 꺼내기
    ax.text(x + 0.1, y, str(y))                 # 점 오른쪽(+0.1)에 값 쓰기
ax.set_xlabel("광고비 (백만 원)")               # 가로축 이름
ax.set_ylabel("매출 (백만 원)")                 # 세로축 이름
ax.set_title("광고비와 매출")                   # 그래프 제목
fig.savefig(IMG / "q3_ad_scatter.png", dpi=100, bbox_inches="tight")   # 그림 파일로 저장
print("저장 완료")                              # 여기까지 오면 저장 성공
