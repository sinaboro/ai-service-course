# 문제 4. 카페 데이터에서 매장(store) × 메뉴(menu)별 판매 수량 합계를 groupby 로 구하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 날짜 · 매장 · 메뉴별 판매 기록 7건 (이 장의 예제가 함께 써요)
df = pd.DataFrame({
    "date": ["10-01", "10-01", "10-02", "10-02", "10-03", "10-03", "10-03"],
    "store": ["Gangnam", "Hongdae", "Gangnam", "Hongdae", "Gangnam", "Hongdae", "Gangnam"],
    "menu": ["Coffee", "Latte", "Latte", "Coffee", "Coffee", "Tea", "Tea"],
    "qty": [10, 5, 8, 12, 7, 4, 6],
    "price": [4000, 4500, 4500, 4000, 4000, 3500, 3500],
})
# TODO 1: 매출 = 수량 × 가격 (열끼리 곱하면 행마다 계산돼요)

# TODO 2: 기준 열이 둘이면 리스트로: 매장으로 먼저 나누고, 그 안에서 메뉴로 또 나눠요

# ▶ 이렇게 나오면 성공
#   store    menu  
#   Gangnam  Coffee    17
#            Latte      8
#            Tea        6
#   Hongdae  Coffee    12
#            Latte      5
#            Tea        4
#   Name: qty, dtype: int64
