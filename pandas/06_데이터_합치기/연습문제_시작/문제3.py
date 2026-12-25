# 문제 3. 문제 2의 결과로 부서별 직원 수를 구하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
emp = pd.DataFrame({"eid": [1, 2, 3], "name": ["Kim", "Lee", "Park"], "dept_id": [10, 20, 10]})
dept = pd.DataFrame({"dept_id": [10, 20], "dept": ["Sales", "IT"]})
# TODO 1: ① 문제 2 처럼 pd.merge 로 두 표를 연결해 df 에 담아요
#         ② df.groupby("dept").size() 로 부서별 행 수(직원 수)를 구해 출력해요

# ▶ 이렇게 나오면 성공
#   dept
#   IT       1
#   Sales    2
#   dtype: int64
