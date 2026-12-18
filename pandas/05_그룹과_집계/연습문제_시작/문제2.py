# 문제 2. 날짜별 매출 합계와 주문 건수를 agg로 구하세요. 열 이름은 total, orders로 하세요.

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

# TODO 2: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#          total  orders
#   date                
#   10-01  62500       2
#   10-02  84000       2
#   10-03  63000       3
