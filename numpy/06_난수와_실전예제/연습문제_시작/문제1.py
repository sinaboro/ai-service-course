# 문제 1. seed=1인 난수 생성기로 동전(0: 뒷면, 1: 앞면)을 1000번 던져 앞면 비율을 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
rng = np.random.default_rng(seed=1)
# TODO 1: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#   앞면 비율: 49.1%
