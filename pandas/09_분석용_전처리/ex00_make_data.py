# ex00_make_data.py : 실습용 카페 회원 데이터 만들기 → data/members.csv
#   (이미 저장소에 들어 있어요. 지우거나 망가뜨렸을 때 다시 실행하세요)
#   일부러 "지저분하게" 만들어요: 중복 행 · "12,000원" 같은 글자 금액 · 빈 값 · 너무 큰 값(이상치)
from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # 넘파이 (관례적으로 np 라는 별명)
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

DATA = Path(__file__).parent / "data"
DATA.mkdir(exist_ok=True)

rng = np.random.default_rng(2026)       # seed 고정 → 언제 실행해도 같은 데이터
n = 60
age = rng.integers(18, 66, size=n)
visits = rng.integers(1, 16, size=n)                       # 한 달 방문 횟수
spend = visits * rng.integers(4000, 9000, size=n) // 100 * 100   # 방문이 많을수록 많이 써요
sat = np.clip(np.round(2 + visits / 5 + rng.normal(0, 0.7, n)), 1, 5).astype(int)  # 만족도 1 ~ 5

df = pd.DataFrame({
    "member_id": [f"M{i:03d}" for i in range(1, n + 1)],
    "age": age.astype(float),
    "gender": rng.choice(["F", "M"], size=n),
    "region": rng.choice(["서울", "경기", "부산"], size=n, p=[0.5, 0.3, 0.2]),
    "channel": rng.choice(["app", "web", "store"], size=n),
    "visits": visits,
    "spend": [f"{v:,}원" for v in spend],                   # "12,000원" 처럼 글자로
    "satisfaction": sat,
})
df.loc[[4, 17, 33], "age"] = np.nan                          # 나이 빈 값
df.loc[[8, 41], "spend"] = "없음"                            # 금액 대신 "없음"
df.loc[[12, 50], "spend"] = ["980,000원", "1,250,000원"]     # 이상치: 단체 주문
df.loc[27, "visits"] = 60                                    # 이상치: 잘못 입력
df["age"] = df["age"].astype("Int64")                        # 빈 값이 있어도 정수로 저장 (58.0 → 58)
df = pd.concat([df, df.iloc[[3, 20, 45]]], ignore_index=True)  # 중복 행 3개

df.to_csv(DATA / "members.csv", index=False, encoding="utf-8-sig")
print(df.shape)
print(df.head())
