# 문제 6. [도전] data/members_clean.csv 에서 satisfaction(만족도)과 상관이 가장 높은 숫자 열을 찾으세요. 그다음 spend 이상치(IQR 밖)를 뺀 표로 visits ↔ spend 상관계수를 다시 구해, 이상치 포함일 때와 비교해 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# TODO 1: 만족도와의 상관 (자기 자신 제외)
#         음수도 강할 수 있어서 abs()

# TODO 2: 정상 범위 안이면 True

# ▶ 이렇게 나오면 성공
#   age       0.09
#   visits    0.41
#   spend    -0.07
#   Name: satisfaction, dtype: float64
#   만족도와 가장 관련 큰 열: visits
#   visits ↔ spend (이상치 포함): 0.02
#   visits ↔ spend (이상치 제외): 0.6
