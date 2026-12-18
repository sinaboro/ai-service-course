# 문제 6. [도전] FamilySize(SibSp + Parch + 1) 열을 만들어 혼자(1) · 소가족(2 ~ 4) · 대가족(5 이상) 생존율(%)을 비교하세요. 그리고 머신러닝용 표를 만들어 titanic_ml.csv 로 저장하세요: Survived · Pclass · Sex(male 0, female 1) · Age · Fare · FamilySize 열과 Embarked 원-핫 열. 완성 표의 shape, 빈 값 총개수, 앞 3줄을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1       # 형제 · 배우자 + 부모 · 자녀 + 나
df["Family"] = pd.cut(df["FamilySize"], bins=[0, 1, 4, 20], labels=["혼자", "소가족", "대가족"])
print((df.groupby("Family", observed=True)["Survived"].mean() * 100).round(1))

ml = df[["Survived", "Pclass", "Sex", "Age", "Fare", "FamilySize", "Embarked"]].copy()
ml["Sex"] = ml["Sex"].map({"male": 0, "female": 1})   # 글자 → 숫자 (딕셔너리로 바꾸기)
ml = pd.get_dummies(ml, columns=["Embarked"], dtype=int)   # Embarked_C · _Q · _S

out = Path(__file__).parent / "titanic_ml.csv"
ml.to_csv(out, index=False)
print(ml.shape)
print("빈 값:", ml.isna().sum().sum())
print(ml.head(3).T)                                   # 열이 많아서 세로로 보기
