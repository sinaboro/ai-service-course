# 문제 2. data/titanic_clean.csv 에서 탄 항구(Embarked: C, Q, S)별 승객 수와 생존율(%)을 한 표로 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: ① df.groupby("Embarked").agg(새이름=("열", "계산")) 으로 표를 만들어요: passengers 는 Survived 의 "count", survival 은 Survived 의 "mean"
#         ② survival 열에 100 을 곱하고 .round(1) 해서 % 로 바꿔요
#         ③ 표를 출력해요

# ▶ 이렇게 나오면 성공
#             passengers  survival
#   Embarked                      
#   C                168      55.4
#   Q                 77      39.0
#   S                646      33.9
