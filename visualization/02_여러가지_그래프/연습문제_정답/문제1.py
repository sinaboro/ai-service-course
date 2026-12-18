# 문제 1. 과목별 평균 국어 78, 영어 85, 수학 72, 과학 80을 세로 막대로 그리고 막대 위에 값을 표시하세요.

import platform  # 운영체제 이름 알아내기 (한글 글꼴 고를 때 사용)
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import matplotlib.pyplot as plt  # 그래프 도구 (관례적으로 plt 라는 별명)
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False  # 마이너스(-) 기호가 네모로 깨지지 않게
IMG = Path("images"); IMG.mkdir(exist_ok=True)   # 그림 저장 폴더 (없으면 만들기)

subjects = ["국어", "영어", "수학", "과학"]     # 막대 이름
avg = [78, 85, 72, 80]                          # 막대 높이
fig, ax = plt.subplots(figsize=(6, 4))          # 도화지(fig)와 그래프 칸(ax)
bars = ax.bar(subjects, avg, color="teal")      # 세로 막대 (bars 에 막대들을 받아 둬요)
ax.bar_label(bars)                              # 막대 위에 값 쓰기
ax.set_ylim(0, 100)                             # 세로축 0 ~ 100
ax.set_title("과목별 평균")                     # 그래프 제목
fig.savefig(IMG / "q1_subject_bar.png", dpi=100, bbox_inches="tight")   # 그림 파일로 저장
print("저장 완료")                              # 여기까지 오면 저장 성공
