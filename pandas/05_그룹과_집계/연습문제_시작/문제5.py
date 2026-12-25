# 문제 5. 메뉴별 주문 건수를 value_counts 로, 매장 × 메뉴 주문 건수 표를 crosstab 으로 출력하세요.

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

# TODO 2: ① menu 열에 .value_counts() 를 써서 메뉴별 주문 건수를 출력해요
#         ② pd.crosstab(행으로 쓸 열, 열로 쓸 열) 에 store 열과 menu 열을 넣어 건수 표를 출력해요

# ▶ 이렇게 나오면 성공
#   menu
#   Coffee    3
#   Latte     2
#   Tea       2
#   Name: count, dtype: int64
#   menu     Coffee  Latte  Tea
#   store                      
#   Gangnam       2      1    1
#   Hongdae       1      1    1
