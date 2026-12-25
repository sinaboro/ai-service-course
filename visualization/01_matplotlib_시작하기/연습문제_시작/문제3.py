# 문제 3. 두 도시의 월평균 기온(서울 [-2, 1, 6, 13, 19, 23], 부산 [3, 5, 9, 14, 18, 21], 1 ~ 6월)을 한 그래프에 다른 선 모양으로 그리고 범례를 붙이세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

# TODO 1: 가로축에 쓸 "1월" ~ "6월" 리스트 months 를 만들어요 (직접 적거나 f-string 과 range 를 써요)
seoul = [-2, 1, 6, 13, 19, 23]                  # 서울 기온
busan = [3, 5, 9, 14, 18, 21]                   # 부산 기온
# TODO 2: ① fig, ax = plt.subplots() 로 도화지와 그래프 칸을 만들어요
#         ② ax.plot 을 두 번 써서 서울은 "o-"(동그라미 + 실선), 부산은 "s--"(네모 + 점선)로 그려요 (label 에 도시 이름)
#         ③ ax.axhline(0) 으로 0도 기준선을 그으면 영하인 달이 잘 보여요
#         ④ ax.set_title(), ax.set_ylabel(), ax.legend() 로 제목 · 세로축 이름 · 범례를 붙여요
#         ⑤ fig.savefig(IMG / "q3_temps.png") 로 저장하고 "저장 완료" 를 출력해요

# ▶ 이렇게 나오면 성공
#   저장 완료
