# 문제 4. 상품 표 {"item": ["A", "B", "C", "D"], "price": [1000, 2500, 1800, 3200]}에 비싼 순서 등수(1등이 가장 비쌈) rank 열을 만들고, nlargest 로 가장 비싼 상품 2개를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({"item": ["A", "B", "C", "D"], "price": [1000, 2500, 1800, 3200]})

# TODO 1: ① price 열에 .rank(ascending=False) 를 써서 비싼 순서 등수를 구하고, .astype(int) 로 정수로 바꿔 df["rank"] 에 넣어요
#         ② df 를 출력해요
#         ③ df.nlargest(2, "price") 로 가장 비싼 상품 2개를 출력해요

# ▶ 이렇게 나오면 성공
#     item  price  rank
#   0    A   1000     4
#   1    B   2500     2
#   2    C   1800     3
#   3    D   3200     1
#     item  price  rank
#   3    D   3200     1
#   1    B   2500     2
