# 문제 4. seed=7 인 난수 생성기로 주사위를 600번 던져, 1 ~ 6 각 눈이 나온 횟수를 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

rng = np.random.default_rng(7)          # seed 가 같으면 매번 같은 결과
dice = rng.integers(1, 7, size=600)     # 1 ~ 6 (끝 7 은 포함 안 돼요)
faces, counts = np.unique(dice, return_counts=True)
for f, c in zip(faces, counts):          # 눈과 횟수를 짝지어 한 줄씩
    print(f, "→", c, "번")
