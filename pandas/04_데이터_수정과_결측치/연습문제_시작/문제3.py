# 문제 3. {"temp": [21.5, None, 23.0, None, 22.5]}에서 빈 값의 개수를 세고, 빈 값을 평균으로 채운 결과를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({"temp": [21.5, None, 23.0, None, 22.5]})
# TODO 1: ① temp 열에 .isna().sum() 을 써서 빈 값의 개수를 세어 "빈 값:" 과 함께 출력해요
#         ② .fillna(평균) 으로 빈 값을 temp 열의 평균 .mean() 으로 채우고 .round(1) 해서 출력해요

# ▶ 이렇게 나오면 성공
#   빈 값: 2
#   0    21.5
#   1    22.3
#   2    23.0
#   3    22.3
#   4    22.5
#   Name: temp, dtype: float64
