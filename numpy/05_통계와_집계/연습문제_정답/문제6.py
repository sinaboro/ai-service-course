# 문제 6. [도전] 3개 반 × 5명 점수 [[70, 85, 90, 65, 80], [88, 92, 75, 60, 95], [55, 70, 82, 91, 68]]에서 반별 평균, 반별 1등의 번호(0부터), 반별로 자기 반 평균 이상인 학생 수를 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

# 행: 반(3개), 열: 학생(5명)
scores = np.array([[70, 85, 90, 65, 80],
                   [88, 92, 75, 60, 95],
                   [55, 70, 82, 91, 68]])

avg = scores.mean(axis=1)                       # axis=1: 가로로 모아서 → 반마다 하나
print("반별 평균:", avg)
print("반별 1등 번호:", scores.argmax(axis=1))   # 반마다 가장 큰 값의 열 위치

# keepdims=True: 결과를 (3, 1) 세로 모양으로 → 각 반 점수와 브로드캐스팅으로 비교
avg_col = scores.mean(axis=1, keepdims=True)
print("평균 이상 학생 수:", (scores >= avg_col).sum(axis=1))  # True 는 1 로 세져요
