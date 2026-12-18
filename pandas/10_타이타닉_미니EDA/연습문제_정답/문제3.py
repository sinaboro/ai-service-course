# 문제 3. data/titanic_clean.csv 에서 객실 등급(Pclass)별 평균 요금, 평균 나이, 생존율(%)을 한 표로 만들어 소수 1자리로 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

table = df.groupby("Pclass").agg(fare=("Fare", "mean"),
                                 age=("Age", "mean"),
                                 survival=("Survived", "mean"))
table["survival"] = table["survival"] * 100
print(table.round(1))
