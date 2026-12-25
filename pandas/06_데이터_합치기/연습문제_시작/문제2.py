# 문제 2. 직원 emp = {"eid": [1, 2, 3], "name": ["Kim", "Lee", "Park"], "dept_id": [10, 20, 10]}와 부서 dept = {"dept_id": [10, 20], "dept": ["Sales", "IT"]}를 연결해 이름과 부서명을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
emp = pd.DataFrame({"eid": [1, 2, 3], "name": ["Kim", "Lee", "Park"], "dept_id": [10, 20, 10]})
dept = pd.DataFrame({"dept_id": [10, 20], "dept": ["Sales", "IT"]})
# TODO 1: ① pd.merge(emp, dept, on="공통 열", how="left") 로 두 표를 연결해 df 에 담아요 (두 표에 모두 있는 열은 dept_id)
#         ② df 에서 name 과 dept 열만 출력해요

# ▶ 이렇게 나오면 성공
#      name   dept
#   0   Kim  Sales
#   1   Lee     IT
#   2  Park  Sales
