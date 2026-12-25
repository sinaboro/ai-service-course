# 문제 2. 3개 지점의 분기별 매출(강남 [50, 60, 70, 65], 홍대 [40, 55, 50, 70], 잠실 [30, 35, 45, 50])을 1행 3열에 sharey=True로 그리고, 각 칸 제목을 지점 이름으로 하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

data = {"강남": [50, 60, 70, 65], "홍대": [40, 55, 50, 70], "잠실": [30, 35, 45, 50]}
q = ["1분기", "2분기", "3분기", "4분기"]        # 가로축 이름표
# TODO 1: ① fig, axes = plt.subplots(1, 3, figsize=(11, 3.5), sharey=True) 로 칸 세 개를 만들어요 (sharey=True 는 세로축 눈금을 똑같이 맞춰요)
#         ② for ax, (name, vals) in zip(axes, data.items()): 로 칸과 지점을 한 쌍씩 꺼내요
#         ③ 반복 안에서 ax.bar 로 분기별 매출 막대를 그리고 ax.set_title() 에 지점 이름을 넣어요
#         ④ 반복이 끝난 뒤 fig.supylabel() 로 세로축 이름을 붙이고 fig.tight_layout() 으로 정리해요
#         ⑤ fig.savefig(IMG / "q2_branches.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   저장 완료
