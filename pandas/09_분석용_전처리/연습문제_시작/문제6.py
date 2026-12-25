# 문제 6. [도전] data/members_clean.csv 에서 satisfaction(만족도)과 상관이 가장 높은 숫자 열을 찾으세요. 그다음 spend 이상치(IQR 밖)를 뺀 표로 visits ↔ spend 상관계수를 다시 구해, 이상치 포함일 때와 비교해 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# TODO 1: ① df 에서 숫자 열 age, visits, spend, satisfaction 만 골라 .corr() 로 상관계수 표를 구해요
#         ② 그중 satisfaction 열을 꺼내고 .drop("satisfaction") 으로 자기 자신을 뺀 뒤 .round(2) 로 출력해요
#         ③ .abs().idxmax() 로 관련이 가장 큰 열을 찾아 출력해요 (음수도 강한 관련이라 절댓값으로 비교)

# TODO 2: ① spend 의 q1, q3 를 .quantile() 로 구하고 iqr = q3 - q1 을 계산해요
#         ② .between(q1 - 1.5 × iqr, q3 + 1.5 × iqr) 로 정상 범위 안이면 True 인 조건을 만들어요
#         ③ visits 와 spend 의 상관계수를 열1.corr(열2) 로 구해 출력해요 (이상치 포함)
#         ④ 조건에 맞는 행만 df.loc[조건, 열] 로 골라 한 번 더 구해 비교해요 (이상치 제외)

# ▶ 이렇게 나오면 성공
#   age       0.09
#   visits    0.41
#   spend    -0.07
#   Name: satisfaction, dtype: float64
#   만족도와 가장 관련 큰 열: visits
#   visits ↔ spend (이상치 포함): 0.02
#   visits ↔ spend (이상치 제외): 0.6
