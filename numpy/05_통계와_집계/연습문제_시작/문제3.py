# 문제 3. names = np.array(["A", "B", "C", "D", "E"]), scores = np.array([70, 95, 82, 60, 88])에서 점수 상위 3명의 이름을 순서대로 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
names = np.array(["A", "B", "C", "D", "E"])
scores = np.array([70, 95, 82, 60, 88])
# TODO 1: ① np.argsort(scores) 로 점수가 작은 순서의 위치를 구해요
#         ② [::-1] 로 뒤집어 큰 순서로 만들고, [:3] 으로 앞 3개 위치만 남겨요
#         ③ names[위치들] 로 이름을 꺼내 출력해요

# ▶ 이렇게 나오면 성공
#   ['B' 'E' 'C']
