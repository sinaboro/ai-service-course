# 문제 3. ["철수", "영희", "민수", "지영", "현우"] 중에서 seed=10으로 중복 없이 2명을 뽑아 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)
rng = np.random.default_rng(seed=10)
people = np.array(["철수", "영희", "민수", "지영", "현우"])
# TODO 1: ① rng.choice(people, size=2, replace=False) 로 2명을 뽑아요 (replace=False 는 같은 사람을 두 번 뽑지 않는다는 뜻)
#         ② "당첨:" 과 함께 출력해요

# ▶ 이렇게 나오면 성공
#   당첨: ['현우' '지영']
