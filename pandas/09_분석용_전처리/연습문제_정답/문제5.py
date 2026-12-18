# 문제 5. [도전] data/members_clean.csv 로 머신러닝 학습용 표를 만드세요: member_id 는 빼고, spend 는 IQR 위쪽 경계로 clip, gender · region · channel 은 원-핫 인코딩, visits 와 spend 는 최소-최대 스케일링. 완성된 표의 shape, 열 목록, 빈 값 총개수, 앞 3줄을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

df = df.drop(columns=["member_id"])                 # 회원 번호는 학습에 쓸모없는 열

# 1) 이상치 잘라내기: spend 의 IQR 위쪽 경계보다 큰 값은 경계 값으로
q1, q3 = df["spend"].quantile(0.25), df["spend"].quantile(0.75)
high = q3 + 1.5 * (q3 - q1)
df["spend"] = df["spend"].clip(upper=high)

# 2) 원-핫 인코딩: 글자 열 → 0/1 열 여러 개
df = pd.get_dummies(df, columns=["gender", "region", "channel"], dtype=int)

# 3) 최소-최대 스케일링: 0 ~ 1 로 (이상치를 먼저 처리해서 값이 고르게 퍼져요)
for col in ["visits", "spend"]:
    df[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

print(df.shape)
print(df.columns.tolist())
print("빈 값:", df.isna().sum().sum())     # 열별 합계를 한 번 더 더해 전체 개수
print(df.head(3).round(2).T)              # 열이 많아서 행 ↔ 열을 바꿔 세로로 보기
