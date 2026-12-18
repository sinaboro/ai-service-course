# 문제 6. [도전] prices = np.array([1200, 3500, 800, 5000, 2700])에서 원본은 그대로 두고, 3000원 이상인 값만 10% 할인한 새 배열을 만드세요. 원본과 새 배열을 모두 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

prices = np.array([1200, 3500, 800, 5000, 2700])

sale = prices.copy()           # copy() 로 따로 복사 → sale 을 바꿔도 prices 는 안전
big = sale >= 3000             # 3000 이상인 자리 True (불리언 배열)
sale[big] = sale[big] * 0.9    # 그 자리만 10% 할인 (정수 배열이라 소수는 버려져요)

print("원본  :", prices)
print("할인가:", sale)
