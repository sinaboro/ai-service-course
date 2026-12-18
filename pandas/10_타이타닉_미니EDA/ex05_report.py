# ex05_report.py : EDA 5단계 — 숫자로 결론 쓰기 (f-문자열로 한 줄 결론 만들기)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

sex = df.groupby("Sex")["Survived"].mean() * 100
cls = df.groupby("Pclass")["Survived"].mean() * 100
child = df.loc[df["Age"] <= 12, "Survived"].mean() * 100
adult = df.loc[df["Age"] > 12, "Survived"].mean() * 100

# 결론은 "숫자 + 비교" 로 써요. :.1f → 소수 1자리
print("[타이타닉 생존 분석 결론]")
print(f"1. 여자 생존율 {sex['female']:.1f}% 는 남자 {sex['male']:.1f}% 의 약 {sex['female'] / sex['male']:.1f}배예요.")
print(f"2. 1등석 {cls[1]:.1f}% → 2등석 {cls[2]:.1f}% → 3등석 {cls[3]:.1f}%, 등급이 낮을수록 적게 살았어요.")
print(f"3. 12세 이하 어린이 생존율 {child:.1f}% 는 나머지 {adult:.1f}% 보다 높아요.")
print("→ 다음 단계(머신러닝)에서는 Sex · Pclass · Age 를 중요한 입력 열로 써 볼 만해요.")
