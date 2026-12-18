# 문제 3. {"temp": [21.5, None, 23.0, None, 22.5]}에서 빈 값의 개수를 세고, 빈 값을 평균으로 채운 결과를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({"temp": [21.5, None, 23.0, None, 22.5]})
# TODO 1: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#   빈 값: 2
#   0    21.5
#   1    22.3
#   2    23.0
#   3    22.3
#   4    22.5
#   Name: temp, dtype: float64
