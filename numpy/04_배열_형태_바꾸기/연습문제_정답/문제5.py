# 문제 5. 1월 매출 [10, 20, 30]과 2월 매출 [15, 25, 35]를 hstack 으로 이어 붙인 배열과 vstack 으로 쌓은 배열을 각각 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

jan = np.array([10, 20, 30])
feb = np.array([15, 25, 35])

print("hstack (옆으로 이어 붙이기):", np.hstack([jan, feb]))  # 1차원 6개
print("vstack (위아래로 쌓기):")
print(np.vstack([jan, feb]))                                  # 2행 3열 표
