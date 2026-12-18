# 문제 5. 주사위 기록 [3, 6, 2, 6, 1, 3, 6, 5, 2, 6]에서 나온 눈의 종류와 각각 몇 번 나왔는지 출력하고, 가장 많이 나온 눈을 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

rolls = np.array([3, 6, 2, 6, 1, 3, 6, 5, 2, 6])
faces, counts = np.unique(rolls, return_counts=True)  # 값 종류 · 각 개수를 함께
print("눈  :", faces)
print("횟수:", counts)
print("가장 많이 나온 눈:", faces[np.argmax(counts)])   # 횟수가 가장 큰 위치의 눈
