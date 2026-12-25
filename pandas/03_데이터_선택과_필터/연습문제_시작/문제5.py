# 문제 5. 연봉이 3500 이상 4500 이하인 직원을 between 으로 골라 이름과 연봉을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Jung", "Kang"],
    "dept": ["Sales", "IT", "IT", "HR", "Sales", "IT"],   # 부서
    "age": [23, 31, 27, 35, 29, 41],            # 나이
    "salary": [3200, 4500, 3900, 4100, 3600, 5200],   # 연봉
})

# TODO 1: ① df["salary"].between(작은 값, 큰 값) 으로 조건을 만들어요 (양 끝 값도 포함돼요)
#         ② df.loc[조건, [열 목록]] 으로 name 과 salary 열을 출력해요

# ▶ 이렇게 나오면 성공
#      name  salary
#   1   Lee    4500
#   2  Park    3900
#   3  Choi    4100
#   4  Jung    3600
