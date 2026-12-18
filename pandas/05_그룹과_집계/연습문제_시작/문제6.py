# 문제 6. [도전] 자기 매장의 평균 매출보다 매출(sales)이 높은 주문만 골라 출력하세요. (힌트: groupby(...)["sales"].transform("mean"))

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

# TODO 2: transform: 그룹 평균을 "원래 행 수 그대로" 돌려줘요 → 행마다 자기 매장의 평균이 붙어요
#         (보기 좋게 반올림해서 정수로 바꿔요)

# ▶ 이렇게 나오면 성공
#       date    store    menu  qty  price  sales  store_avg
#   0  10-01  Gangnam  Coffee   10   4000  40000      31250
#   2  10-02  Gangnam   Latte    8   4500  36000      31250
#   3  10-02  Hongdae  Coffee   12   4000  48000      28167
