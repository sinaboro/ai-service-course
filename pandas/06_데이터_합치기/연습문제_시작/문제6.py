# 문제 6. [도전] 주문 표의 상품 열 이름은 product_id, 상품 표는 pid 로 서로 달라요. 두 표를 합쳐 상품별 매출(qty × price) 합계를 많은 순으로 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

orders = pd.DataFrame({"oid": [1, 2, 3, 4, 5],
                       "product_id": ["P1", "P2", "P1", "P3", "P2"],
                       "qty": [2, 1, 3, 5, 2]})
products = pd.DataFrame({"pid": ["P1", "P2", "P3"],
                         "name": ["볼펜", "공책", "지우개"],
                         "price": [1500, 3000, 500]})

# TODO 1: ① orders.merge(products, left_on=왼쪽 표의 열, right_on=오른쪽 표의 열) 로 합쳐요 (열 이름이 달라서 on 하나로는 안 돼요)
#         ② qty × price 로 amount 열을 만들어요
#         ③ name 별 amount 합계를 구하고 많은 순으로 정렬해 출력해요

# ▶ 이렇게 나오면 성공
#   name
#   공책     9000
#   볼펜     7500
#   지우개    2500
#   Name: amount, dtype: int64
