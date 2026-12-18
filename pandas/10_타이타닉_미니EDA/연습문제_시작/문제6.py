# 문제 6. [도전] FamilySize(SibSp + Parch + 1) 열을 만들어 혼자(1) · 소가족(2 ~ 4) · 대가족(5 이상) 생존율(%)을 비교하세요. 그리고 머신러닝용 표를 만들어 titanic_ml.csv 로 저장하세요: Survived · Pclass · Sex(male 0, female 1) · Age · Fare · FamilySize 열과 Embarked 원-핫 열. 완성 표의 shape, 빈 값 총개수, 앞 3줄을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: 형제 · 배우자 + 부모 · 자녀 + 나

# TODO 2: 글자 → 숫자 (딕셔너리로 바꾸기)
#         Embarked_C · _Q · _S

# TODO 3: 열이 많아서 세로로 보기

# ▶ 이렇게 나오면 성공
#   Family
#   혼자     30.4
#   소가족    57.9
#   대가족    16.1
#   Name: Survived, dtype: float64
#   (891, 9)
#   빈 값: 0
#                   0        1       2
#   Survived     0.00   1.0000   1.000
#   Pclass       3.00   1.0000   3.000
#   Sex          0.00   1.0000   1.000
#   Age         22.00  38.0000  26.000
#   Fare         7.25  71.2833   7.925
#   FamilySize   2.00   2.0000   1.000
#   Embarked_C   0.00   1.0000   0.000
#   Embarked_Q   0.00   0.0000   0.000
#   Embarked_S   1.00   0.0000   1.000
