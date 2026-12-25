# 문제 5. 문제 4의 DataFrame 에서 열 이름을 {"name": "이름", "age": "나이"}로 바꾸고, 이름 열을 인덱스로 만들어 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame([
    {"name": "Kim", "age": 25},
    {"name": "Lee", "age": 31},
    {"name": "Park", "age": 28},
])

# TODO 1: ① df.rename(columns={...}) 로 열 이름 두 개를 한글로 바꿔 다시 df 에 담아요
#         ② df.set_index("이름") 으로 이름 열을 인덱스로 만들어 다시 df 에 담아요
#         ③ df 를 출력해요

# ▶ 이렇게 나오면 성공
#         나이
#   이름      
#   Kim   25
#   Lee   31
#   Park  28
