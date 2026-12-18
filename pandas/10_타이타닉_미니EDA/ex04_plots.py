# ex04_plots.py : EDA 4단계 — 그래프로 보기 (pandas 의 .plot 으로 막대그래프 2장 → images/)
#   그래프는 다음 과정(시각화)에서 자세히 배워요. 여기서는 따라 쳐 보세요.
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import platform                  # 운영체제 이름 (한글 글꼴 고르기용)
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)
import matplotlib.pyplot as plt  # 그래프 라이브러리 (pandas .plot 이 안에서 써요)

# 한글 글꼴: 윈도우는 맑은 고딕, 맥은 애플고딕
plt.rcParams["font.family"] = {"Windows": "Malgun Gothic", "Darwin": "AppleGothic"}.get(platform.system(), "NanumGothic")
plt.rcParams["axes.unicode_minus"] = False   # 한글 글꼴에서 - 기호가 깨지지 않게

HERE = Path(__file__).parent
IMG = HERE / "images"
IMG.mkdir(exist_ok=True)
df = pd.read_csv(HERE / "data" / "titanic_clean.csv")

# 그래프 1) 성별 생존율
rate = df.groupby("Sex")["Survived"].mean() * 100
ax = rate.plot.bar(color=["tab:red", "tab:blue"], rot=0, figsize=(5, 4))  # rot=0: 글자 눕히지 않기
ax.set_title("성별 생존율 (%)")
ax.set_xlabel("")
plt.tight_layout()               # 글자가 잘리지 않게 여백 맞추기
plt.savefig(IMG / "ex04_sex.png", dpi=100)
plt.close()                      # 다음 그래프를 새 도화지에 그리려고 닫아요

# 그래프 2) 성별 × 등급 생존율 (막대를 나란히)
pt = df.pivot_table(index="Pclass", columns="Sex", values="Survived", aggfunc="mean") * 100
ax = pt.plot.bar(rot=0, figsize=(6, 4))
ax.set_title("등급 · 성별 생존율 (%)")
ax.set_xlabel("객실 등급")
plt.tight_layout()
plt.savefig(IMG / "ex04_class_sex.png", dpi=100)
plt.close()
print("저장:", "images/ex04_sex.png, images/ex04_class_sex.png")
