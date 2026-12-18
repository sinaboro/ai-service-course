# 문제 5. 같은 두 표를 how="outer" 와 indicator=True 로 합쳐서, 각 행이 어느 표에서 왔는지(_merge 열) 확인하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

students = pd.DataFrame({"sid": [1, 2, 3, 4], "name": ["민수", "서연", "지훈", "하은"]})
scores = pd.DataFrame({"sid": [1, 2, 4, 5], "score": [88, 92, 75, 60]})   # 3번은 점수 없음, 5번은 명단에 없음

# TODO 1: indicator=True: _merge 열에 both(둘 다) / left_only / right_only 를 적어 줘요

# ▶ 이렇게 나오면 성공
#      sid name  score      _merge
#   0    1   민수   88.0        both
#   1    2   서연   92.0        both
#   2    3   지훈    NaN   left_only
#   3    4   하은   75.0        both
#   4    5  NaN   60.0  right_only
