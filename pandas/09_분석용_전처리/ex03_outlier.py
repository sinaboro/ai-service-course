# ex03_outlier.py : 이상치 찾기 — 사분위수(quantile)와 IQR 규칙, 지우기 vs 잘라내기(clip)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")   # ex02 가 만든 정리된 파일

s = df["spend"]
q1 = s.quantile(0.25)            # 아래에서 25% 위치 값
q3 = s.quantile(0.75)            # 아래에서 75% 위치 값
iqr = q3 - q1                    # 가운데 50% 가 퍼진 폭
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr    # 이 범위를 벗어나면 이상치로 봐요
print("Q1:", q1, "Q3:", q3, "IQR:", iqr)
print("정상 범위:", low, "~", high)

out = (s < low) | (s > high)
print("이상치 행:")
print(df.loc[out, ["member_id", "visits", "spend"]])

# 방법 1) 지우기: 이상치 행을 빼고 남기기
removed = df[~out]               # ~ 는 반대 (이상치가 아닌 행)
# 방법 2) 잘라내기: 범위 밖 값을 경계 값으로 바꾸기 (행 수는 그대로)
clipped = s.clip(lower=low, upper=high)

print("평균 (원래)   :", round(s.mean()))
print("평균 (지우기) :", round(removed["spend"].mean()), "/ 행 수", len(removed))
print("평균 (clip)   :", round(clipped.mean()), "/ 행 수", len(clipped))
