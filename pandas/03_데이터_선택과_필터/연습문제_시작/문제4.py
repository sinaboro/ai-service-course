# 문제 4. 직원 데이터에서 IT 또는 HR 부서 직원을 isin 으로 골라 이름과 부서를 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Jung", "Kang"],
    "dept": ["Sales", "IT", "IT", "HR", "Sales", "IT"],   # 부서
    "age": [23, 31, 27, 35, 29, 41],            # 나이
    "salary": [3200, 4500, 3900, 4100, 3600, 5200],   # 연봉
})

# TODO 1: ① df["dept"].isin([부서 목록]) 으로 IT 또는 HR 이면 True 인 조건을 만들어요
#         ② df.loc[조건, [열 목록]] 으로 name 과 dept 열을 출력해요

# ▶ 이렇게 나오면 성공
#      name dept
#   1   Lee   IT
#   2  Park   IT
#   3  Choi   HR
#   5  Kang   IT
