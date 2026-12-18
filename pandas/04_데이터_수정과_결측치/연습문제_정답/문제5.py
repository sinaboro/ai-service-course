# 문제 5. {"name": ["Kim", "Lee", "Park", "Choi"], "score": [88, None, 75, None]}에서 빈 값이 있는 행을 지운 표와, 빈 값을 0 으로 채운 표를 각각 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({"name": ["Kim", "Lee", "Park", "Choi"],
                   "score": [88, None, 75, None]})   # None 은 빈 값(NaN)이 돼요

print(df.dropna())      # 빈 값이 있는 행을 지운 새 표
print(df.fillna(0))     # 빈 값을 0 으로 채운 새 표 (원래 df 는 그대로)
