# 문제 2. data/titanic_clean.csv 에서 탄 항구(Embarked: C, Q, S)별 승객 수와 생존율(%)을 한 표로 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# agg(새이름=(열, 통계)) 로 두 가지를 한 번에
summary = df.groupby("Embarked").agg(passengers=("Survived", "count"),
                                     survival=("Survived", "mean"))
summary["survival"] = (summary["survival"] * 100).round(1)   # 비율 → %
print(summary)
