# 문제 3. ["A", "B", "A", "C", "A", "B"]의 값별 개수를 value_counts()로 구하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
s = pd.Series(["A", "B", "A", "C", "A", "B"])
# TODO 1: s.value_counts() 의 결과를 출력해요 (값마다 몇 번 나왔는지 많은 순으로 보여 줘요)

# ▶ 이렇게 나오면 성공
#   A    3
#   B    2
#   C    1
#   Name: count, dtype: int64
