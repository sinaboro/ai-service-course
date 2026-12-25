# 문제 2. 문제 1의 DataFrame에서 product를 인덱스로 만들고 shape를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({"product": ["Pen", "Note", "Bag"], "price": [1500, 3000, 25000], "stock": [30, 12, 5]})
# TODO 1: ① df.set_index("product") 로 product 열을 인덱스로 만들어 다시 df 에 담아요
#         ② df.shape 를 출력해요 (인덱스가 된 열은 열 수에서 빠져요)

# ▶ 이렇게 나오면 성공
#   (3, 2)
