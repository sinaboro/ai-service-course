# 문제 1. 1행 2열 subplots로 왼쪽에는 [10, 20, 15, 30] 선 그래프, 오른쪽에는 같은 값의 막대 그래프를 그리고 전체 제목 "같은 데이터, 다른 그래프"를 붙이세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

labels = ["1주", "2주", "3주", "4주"]           # 가로축 이름표
data = [10, 20, 15, 30]                         # 값 4개
# TODO 1: ① fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5)) 로 1행 2열 칸 두 개를 만들어요
#         ② 왼쪽 ax1 에 plot 으로 선 그래프, 오른쪽 ax2 에 bar 로 막대 그래프를 그려요 (가로축은 labels, 값은 data)
#         ③ ax1.set_title(), ax2.set_title() 로 칸마다 제목을 붙여요
#         ④ fig.suptitle() 로 도화지 전체 제목을 붙이고, fig.tight_layout() 으로 글자가 안 겹치게 정리해요
#         ⑤ fig.savefig(IMG / "q1_same_data.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   저장 완료
