# 문제 4. 섭씨 온도 [0, 15, 30, 100]을 화씨(섭씨 × 9 / 5 + 32)로 바꿔 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

celsius = np.array([0, 15, 30, 100])
fahrenheit = celsius * 9 / 5 + 32   # for 문 없이 모든 값에 한 번에 계산 (브로드캐스팅)
print(fahrenheit)
