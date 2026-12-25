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
# TODO 1: df["sales"] 열을 만들어요: 수량(qty) 열 × 가격(price) 열

# TODO 2: ① df.groupby("date") 로 날짜별로 묶어요
#         ② .agg(새이름=("열", "계산")) 모양으로 total 은 sales 의 "sum", orders 는 sales 의 "count" 를 구해 출력해요

# ▶ 이렇게 나오면 성공
#          total  orders
#   date                
#   10-01  62500       2
#   10-02  84000       2
#   10-03  63000       3
