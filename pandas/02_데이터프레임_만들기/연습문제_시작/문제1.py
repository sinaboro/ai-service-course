# 문제 1. 상품(product), 가격(price), 재고(stock) 열을 가진 DataFrame을 만드세요. 데이터: (Pen, 1500, 30), (Note, 3000, 12), (Bag, 25000, 5)

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
df = pd.DataFrame({
    "product": ["Pen", "Note", "Bag"],
    "price": [1500, 3000, 25000],               # 열 이름: 값 목록
    "stock": [30, 12, 5],                       # 값 개수는 행 수(3)와 같게
})
# TODO 1: ① 위의 표 만드는 코드({"열 이름": [값 목록]} 모양)를 읽어 본 뒤, print() 로 df 를 출력해요
#         ② 다 되면 상품 하나를 더 넣어 보세요 (세 목록에 값을 하나씩 늘려야 해요)

# ▶ 이렇게 나오면 성공
#     product  price  stock
#   0     Pen   1500     30
#   1    Note   3000     12
#   2     Bag  25000      5
