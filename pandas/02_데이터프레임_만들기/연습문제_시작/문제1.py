# 문제 1. 상품(product), 가격(price), 재고(stock) 열을 가진 DataFrame을 만드세요. 데이터: (Pen, 1500, 30), (Note, 3000, 12), (Bag, 25000, 5)

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({
    "product": ["Pen", "Note", "Bag"],
    "price": [1500, 3000, 25000],               # 열 이름: 값 목록
    "stock": [30, 12, 5],                       # 값 개수는 행 수(3)와 같게
})
# TODO 1: 표 모양으로 출력

# ▶ 이렇게 나오면 성공
#     product  price  stock
#   0     Pen   1500     30
#   1    Note   3000     12
#   2     Bag  25000      5
