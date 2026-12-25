# 문제 4. 딕셔너리 리스트 [{"name": "Kim", "age": 25}, {"name": "Lee", "age": 31}, {"name": "Park", "age": 28}]로 DataFrame 을 만들고, 앞 2줄과 shape 를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

rows = [
    {"name": "Kim", "age": 25},   # 딕셔너리 하나 = 한 줄(행)
    {"name": "Lee", "age": 31},
    {"name": "Park", "age": 28},
]
df = pd.DataFrame(rows)
# TODO 1: ① df.head(2) 로 앞 2줄을 출력해요
#         ② df.shape 로 (행 수, 열 수) 를 출력해요

# ▶ 이렇게 나오면 성공
#     name  age
#   0  Kim   25
#   1  Lee   31
#   (3, 2)
