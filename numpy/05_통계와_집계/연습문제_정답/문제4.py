# 문제 4. 월별 지출 [120, 85, 140, 95, 110, 130] (단위: 만 원)의 누적 합계를 구하고, 누적 지출이 처음으로 500을 넘는 달(1부터 셈)을 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

spend = np.array([120, 85, 140, 95, 110, 130])
total = np.cumsum(spend)          # 누적 합계: 앞에서부터 차례로 더한 값
print("누적 지출:", total)

over = total > 500                # 500 을 넘은 달은 True
month = np.argmax(over) + 1       # 첫 번째 True 의 위치 (번호는 0부터라 +1)
print("500만 원을 처음 넘는 달:", month, "월")
