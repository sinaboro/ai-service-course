# 문제 3. 두 도시의 월평균 기온(서울 [-2, 1, 6, 13, 19, 23], 부산 [3, 5, 9, 14, 18, 21], 1 ~ 6월)을 한 그래프에 다른 선 모양으로 그리고 범례를 붙이세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

# TODO 1: ["1월", ..., "6월"]
seoul = [-2, 1, 6, 13, 19, 23]                  # 서울 기온
busan = [3, 5, 9, 14, 18, 21]                   # 부산 기온
# TODO 2: 도화지(fig)와 그래프 칸(ax)
#         "o-" = 동그라미 + 실선
#         "s--" = 네모 + 점선
#         0도 기준선
#         그래프 제목
#         세로축 이름
#         label 들을 범례로 표시
#         그림 파일로 저장
#         여기까지 오면 저장 성공

# ▶ 이렇게 나오면 성공
#   저장 완료
