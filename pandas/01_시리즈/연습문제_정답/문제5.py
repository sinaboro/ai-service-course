# 문제 5. 같은 과일 가격을 모두 10% 올린 새 Series 를 정수로 만들고, 올린 가격이 2000원 이하인 과일의 개수를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 과일 이름이 라벨(index), 가격이 값
prices = pd.Series({"사과": 1500, "바나나": 800, "딸기": 4000, "포도": 3000})

new_prices = (prices * 1.1).astype(int)   # 모든 값에 한 번에 × 1.1, 소수는 버려서 정수로
print(new_prices)
print("2000원 이하:", (new_prices <= 2000).sum(), "개")  # True 개수 세기
