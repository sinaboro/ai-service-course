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
# TODO 1: df["sales"] 열을 만들어요: 수량(qty) 열 × 가격(price) 열

# TODO 2: ① 기준 열이 둘이므로 groupby 에 ["store", "menu"] 처럼 리스트로 넣어요
#         ② qty 열의 합계 .sum() 을 구해 출력해요

# ▶ 이렇게 나오면 성공
#   store    menu  
#   Gangnam  Coffee    17
#            Latte      8
#            Tea        6
#   Hongdae  Coffee    12
#            Latte      5
#            Tea        4
#   Name: qty, dtype: int64
