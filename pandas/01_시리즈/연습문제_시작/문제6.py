# 문제 6. [도전] 1월 판매량 {"A": 10, "B": 20, "C": 30}과 2월 판매량 {"B": 5, "C": 15, "D": 25}를 Series 로 만들어 더하세요. 그냥 + 로 더한 결과와 add(..., fill_value=0) 로 더한 결과를 비교해 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

jan = pd.Series({"A": 10, "B": 20, "C": 30})
feb = pd.Series({"B": 5, "C": 15, "D": 25})

# TODO 1: ① 설명 글자를 출력하고, jan + feb 를 출력해요 (한쪽에만 있는 A, D 는 NaN 이 돼요)
#         ② 설명 글자를 출력하고, jan.add(feb, fill_value=0) 을 출력해요 (없는 쪽을 0 으로 보고 더해요)

# ▶ 이렇게 나오면 성공
#   + 로 더하기 (짝이 없으면 NaN):
#   A     NaN
#   B    25.0
#   C    45.0
#   D     NaN
#   dtype: float64
#   add(fill_value=0) (없는 쪽은 0 으로 보고 더하기):
#   A    10.0
#   B    25.0
#   C    45.0
#   D    25.0
#   dtype: float64
