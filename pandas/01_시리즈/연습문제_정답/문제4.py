# 문제 4. 과일 가격 Series {"사과": 1500, "바나나": 800, "딸기": 4000, "포도": 3000}를 비싼 순서로 정렬해 출력하고, 가장 싼 과일 이름을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 과일 이름이 라벨(index), 가격이 값
prices = pd.Series({"사과": 1500, "바나나": 800, "딸기": 4000, "포도": 3000})

print(prices.sort_values(ascending=False))   # ascending=False: 큰 값부터 (내림차순)
print("가장 싼 과일:", prices.idxmin())       # 최솟값의 라벨(이름)
