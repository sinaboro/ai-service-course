# 문제 6. [도전] 원주율 어림하기: seed=42 로 0 ~ 1 사이 점 (x, y) 를 100,000개 뽑아, x² + y² ≤ 1 (원 안)인 점의 비율 × 4 를 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

rng = np.random.default_rng(42)
n = 100_000                       # 밑줄은 자릿수 구분용 (100000 과 같아요)
x = rng.random(n)                 # 0 이상 1 미만 실수 n 개
y = rng.random(n)

inside = x**2 + y**2 <= 1         # 원(반지름 1) 의 1/4 안에 들어간 점은 True
ratio = inside.mean()             # True 를 1 로 본 평균 = 원 안 비율
print("원 안 비율:", ratio)
print("원주율 어림값:", ratio * 4)  # 넓이 비율 = π/4 이므로 × 4
