# 문제 4. np.arange(12)를 reshape(3, -1)로 바꾸고 결과와 shape 를 출력하세요. -1 자리에 몇이 들어갔는지 확인하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

a = np.arange(12)
b = a.reshape(3, -1)   # -1: "나머지는 알아서 계산해 줘" → 12 ÷ 3 = 4
print(b)
print(b.shape)
