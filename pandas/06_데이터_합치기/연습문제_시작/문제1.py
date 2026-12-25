# 문제 1. 두 표 a = {"city": ["Seoul", "Busan"], "pop": [940, 330]}, b = {"city": ["Daegu"], "pop": [236]}를 위아래로 합치고 인덱스를 새로 매기세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
a = pd.DataFrame({"city": ["Seoul", "Busan"], "pop": [940, 330]})
b = pd.DataFrame({"city": ["Daegu"], "pop": [236]})
# TODO 1: ① pd.concat([a, b]) 로 두 표를 위아래로 합쳐요
#         ② ignore_index=True 를 더해 인덱스를 0부터 새로 매기고 출력해요

# ▶ 이렇게 나오면 성공
#       city  pop
#   0  Seoul  940
#   1  Busan  330
#   2  Daegu  236
