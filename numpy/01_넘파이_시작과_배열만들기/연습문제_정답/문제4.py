# 문제 4. 키(cm) [160.5, 172.3, 168.0]를 배열로 만들어 dtype 을 출력하고, 정수로 바꾼 배열과 그 dtype 도 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

heights = np.array([160.5, 172.3, 168.0])  # 소수가 있으니 실수(float) 배열이 돼요
print(heights, heights.dtype)

# astype(int): 정수로 바꿔요. 반올림이 아니라 소수 부분을 버려요 (172.3 → 172)
heights_int = heights.astype(int)
print(heights_int, heights_int.dtype)
