# 문제 4. 상품 표 {"item": ["A", "B", "C", "D"], "price": [1000, 2500, 1800, 3200]}에 비싼 순서 등수(1등이 가장 비쌈) rank 열을 만들고, nlargest 로 가장 비싼 상품 2개를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({"item": ["A", "B", "C", "D"], "price": [1000, 2500, 1800, 3200]})

# ascending=False: 큰 값이 1등. 결과가 실수(1.0)로 나와서 정수로 바꿔요
df["rank"] = df["price"].rank(ascending=False).astype(int)
print(df)
print(df.nlargest(2, "price"))   # price 가 큰 2개 행
