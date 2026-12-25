# 문제 4. 키(cm) [160.5, 172.3, 168.0]를 배열로 만들어 dtype 을 출력하고, 정수로 바꾼 배열과 그 dtype 도 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

heights = np.array([160.5, 172.3, 168.0])  # 소수가 있으니 실수(float) 배열이 돼요
# TODO 1: heights 와 heights.dtype(자료형)을 한 줄에 출력해요

# TODO 2: ① heights.astype(int) 로 정수 배열을 만들어 새 변수에 담아요 (반올림이 아니라 소수 부분을 버려요: 172.3 → 172)
#         ② 새 배열과 그 dtype 을 한 줄에 출력해요

# ▶ 이렇게 나오면 성공
#   [160.5 172.3 168. ] float64
#   [160 172 168] int64
