# 문제 2. 직원 emp = {"eid": [1, 2, 3], "name": ["Kim", "Lee", "Park"], "dept_id": [10, 20, 10]}와 부서 dept = {"dept_id": [10, 20], "dept": ["Sales", "IT"]}를 연결해 이름과 부서명을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)
emp = pd.DataFrame({"eid": [1, 2, 3], "name": ["Kim", "Lee", "Park"], "dept_id": [10, 20, 10]})
dept = pd.DataFrame({"dept_id": [10, 20], "dept": ["Sales", "IT"]})
# TODO 1: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#      name   dept
#   0   Kim  Sales
#   1   Lee     IT
#   2  Park  Sales
