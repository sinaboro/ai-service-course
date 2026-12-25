# 문제 4. seed=7 인 난수 생성기로 주사위를 600번 던져, 1 ~ 6 각 눈이 나온 횟수를 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

rng = np.random.default_rng(7)          # seed 가 같으면 매번 같은 결과
# TODO 1: ① rng.integers 로 1 ~ 6 을 600개 뽑아요 (끝 숫자는 포함되지 않아요)
#         ② np.unique(배열, return_counts=True) 로 눈과 횟수를 구해요
#         ③ for 와 zip 으로 눈과 횟수를 한 쌍씩 꺼내 "눈 → 횟수 번" 모양으로 출력해요

# ▶ 이렇게 나오면 성공
#   1 → 97 번
#   2 → 94 번
#   3 → 91 번
#   4 → 107 번
#   5 → 102 번
#   6 → 109 번
