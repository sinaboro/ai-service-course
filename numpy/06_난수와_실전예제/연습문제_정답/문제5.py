# 문제 5. seed=0 으로 평균 170, 표준편차 6인 키 데이터 1000개를 만들고, 평균과 표준편차(소수 1자리), 180cm 이상인 사람 수를 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

rng = np.random.default_rng(0)
heights = rng.normal(170, 6, size=1000)   # 정규분포: (평균, 표준편차, 개수)
print("평균    :", heights.mean().round(1))
print("표준편차:", heights.std().round(1))
print("180 이상:", (heights >= 180).sum(), "명")  # True 개수 = 조건에 맞는 사람 수
