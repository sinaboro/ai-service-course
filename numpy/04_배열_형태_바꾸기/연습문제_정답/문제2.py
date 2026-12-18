# 문제 2. a = np.array([1, 2, 3]), b = np.array([4, 5, 6]), c = np.array([7, 8, 9])를 쌓아 3×3 배열을 만들고 1차원으로 펼쳐 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
c = np.array([7, 8, 9])                         # 1차원 배열 세 개
m = np.vstack([a, b, c])                        # 위아래로 쌓기 → 3×3
print(m)                                        # 2차원으로 출력
print(m.flatten())                              # 한 줄로 펼치기 → [1 ... 9]
