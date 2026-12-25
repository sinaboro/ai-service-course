# 문제 1. df = pd.DataFrame({"item": ["A", "B", "C"], "price": [1000, 2500, 1800], "qty": [3, 1, 4]})에 amount(price × qty) 열을 추가하고 amount가 큰 순으로 정렬하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({"item": ["A", "B", "C"], "price": [1000, 2500, 1800], "qty": [3, 1, 4]})
# TODO 1: ① df["amount"] 에 price 열과 qty 열을 곱한 값을 넣어 새 열을 만들어요
#         ② df.sort_values("amount", ascending=False) 로 큰 순서로 정렬해 출력해요

# ▶ 이렇게 나오면 성공
#     item  price  qty  amount
#   2    C   1800    4    7200
#   0    A   1000    3    3000
#   1    B   2500    1    2500
