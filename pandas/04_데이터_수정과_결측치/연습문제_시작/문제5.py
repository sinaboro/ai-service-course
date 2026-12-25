# 문제 5. {"name": ["Kim", "Lee", "Park", "Choi"], "score": [88, None, 75, None]}에서 빈 값이 있는 행을 지운 표와, 빈 값을 0 으로 채운 표를 각각 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({"name": ["Kim", "Lee", "Park", "Choi"],
                   "score": [88, None, 75, None]})   # None 은 빈 값(NaN)이 돼요

# TODO 1: ① df.dropna() 로 빈 값이 있는 행을 지운 표를 출력해요
#         ② df.fillna(0) 으로 빈 값을 0 으로 채운 표를 출력해요 (둘 다 새 표를 돌려주고 df 는 그대로예요)

# ▶ 이렇게 나오면 성공
#      name  score
#   0   Kim   88.0
#   2  Park   75.0
#      name  score
#   0   Kim   88.0
#   1   Lee    0.0
#   2  Park   75.0
#   3  Choi    0.0
