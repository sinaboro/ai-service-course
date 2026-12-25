# 문제 3. 문제 1의 DataFrame에서 price 열 이름을 price_won으로 바꾸고 열 이름 목록을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({"product": ["Pen", "Note", "Bag"], "price": [1500, 3000, 25000], "stock": [30, 12, 5]})
# TODO 1: ① df.rename(columns={"옛 이름": "새 이름"}) 으로 price 를 price_won 으로 바꿔 다시 df 에 담아요
#         ② df.columns.tolist() 로 열 이름 목록을 출력해요

# ▶ 이렇게 나오면 성공
#   ['product', 'price_won', 'stock']
