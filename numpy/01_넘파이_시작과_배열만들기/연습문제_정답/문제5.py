# 문제 5. np.zeros 로 3행 3열 배열을 만들고 ndim · shape · size · dtype 을 한 줄씩 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

z = np.zeros((3, 3))  # 모양은 괄호 하나로 묶어서 (행, 열) 로 줘요
print(z)
print("ndim :", z.ndim)    # 차원 수 (2차원)
print("shape:", z.shape)   # 모양 (행, 열)
print("size :", z.size)    # 전체 값 개수 (3 × 3)
print("dtype:", z.dtype)   # zeros 는 기본이 실수(float64)
