# 문제 2. seed=3으로 1 ~ 100 사이 정수 20개를 만들고, 50 이상인 값의 개수와 평균(소수 1자리)을 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
rng = np.random.default_rng(seed=3)
# TODO 1: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#   50 이상: 7개, 평균 73.7
