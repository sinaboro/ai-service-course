# 문제 3. data/members_clean.csv 에서 visits(방문 횟수)의 IQR 규칙으로 이상치를 찾아 그 회원의 member_id 와 visits 를 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members_clean.csv")

# TODO 1: ① visits 열에 .quantile(0.25) 와 .quantile(0.75) 를 써서 q1, q3 를 구해요
#         ② iqr = q3 - q1 로 정하고, 정상 범위를 q1 - 1.5 × iqr ~ q3 + 1.5 × iqr 로 계산해 출력해요
#         ③ 범위보다 작거나(|) 큰 행을 골라 member_id 와 visits 열을 출력해요 (조건마다 괄호)

# ▶ 이렇게 나오면 성공
#   정상 범위: -3.625 ~ 21.375
#      member_id  visits
#   27      M028      60
