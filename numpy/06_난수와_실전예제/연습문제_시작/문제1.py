# 문제 1. seed=1인 난수 생성기로 동전(0: 뒷면, 1: 앞면)을 1000번 던져 앞면 비율을 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
rng = np.random.default_rng(seed=1)
# TODO 1: ① rng.integers(시작, 끝, size=개수) 로 0 또는 1 을 1000개 뽑아요 (끝 숫자는 포함되지 않아요)
#         ② 앞면이 1 이므로 평균 .mean() 이 앞면 비율이에요 → f-string 의 :.1% 로 출력해요

# ▶ 이렇게 나오면 성공
#   앞면 비율: 49.1%
