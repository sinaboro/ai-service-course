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
# 매출 = 수량 × 가격 (열끼리 곱하면 행마다 계산돼요)
df["sales"] = df["qty"] * df["price"]

print(df["menu"].value_counts())                 # 메뉴 값이 몇 번 나왔는지 (주문 건수)
print(pd.crosstab(df["store"], df["menu"]))      # 행: 매장, 열: 메뉴, 칸: 건수
