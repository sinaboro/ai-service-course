# 문제 4. 섭씨 온도 [0, 15, 30, 100]을 화씨(섭씨 × 9 / 5 + 32)로 바꿔 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

celsius = np.array([0, 15, 30, 100])
# TODO 1: ① 문제의 공식을 celsius 배열에 그대로 써서 fahrenheit 에 담아요 (for 문 없이 한 번에 계산돼요)
#         ② fahrenheit 를 출력해요

# ▶ 이렇게 나오면 성공
#   [ 32.  59.  86. 212.]
