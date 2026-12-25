# 문제 6. [도전] FamilySize(SibSp + Parch + 1) 열을 만들어 혼자(1) · 소가족(2 ~ 4) · 대가족(5 이상) 생존율(%)을 비교하세요. 그리고 머신러닝용 표를 만들어 titanic_ml.csv 로 저장하세요: Survived · Pclass · Sex(male 0, female 1) · Age · Fare · FamilySize 열과 Embarked 원-핫 열. 완성 표의 shape, 빈 값 총개수, 앞 3줄을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: ① SibSp + Parch + 1(나) 로 FamilySize 열을 만들어요
#         ② pd.cut(FamilySize 열, bins=[0, 1, 4, 20], labels=["혼자", "소가족", "대가족"]) 으로 Family 열을 만들어요
#         ③ groupby("Family", observed=True) 로 Survived 평균 × 100 을 구해 .round(1) 로 출력해요

# TODO 2: ① 필요한 열 7개(Survived, Pclass, Sex, Age, Fare, FamilySize, Embarked)만 골라 .copy() 로 ml 을 만들어요
#         ② Sex 열에 .map({"male": 0, "female": 1}) 을 써서 숫자로 바꿔요
#         ③ pd.get_dummies(ml, columns=["Embarked"], dtype=int) 로 항구를 0/1 열로 바꿔 다시 ml 에 담아요

# TODO 3: ① Path(__file__).parent / "titanic_ml.csv" 에 .to_csv(경로, index=False) 로 저장해요
#         ② ml.shape, 빈 값 전체 개수 .isna().sum().sum(), 앞 3줄 ml.head(3).T 를 차례로 출력해요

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
