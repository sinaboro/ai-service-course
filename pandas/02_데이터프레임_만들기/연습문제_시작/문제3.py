# 문제 3. 문제 1의 DataFrame에서 price 열 이름을 price_won으로 바꾸고 열 이름 목록을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({"product": ["Pen", "Note", "Bag"], "price": [1500, 3000, 25000], "stock": [30, 12, 5]})
# TODO 1: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#   ['product', 'price_won', 'stock']
