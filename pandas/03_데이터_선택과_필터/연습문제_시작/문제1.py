# 문제 1. 직원 데이터에서 Sales 부서 직원의 이름과 연봉만 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Jung", "Kang"],
    "dept": ["Sales", "IT", "IT", "HR", "Sales", "IT"],   # 부서
    "age": [23, 31, 27, 35, 29, 41],            # 나이
    "salary": [3200, 4500, 3900, 4100, 3600, 5200],   # 연봉
})

# TODO 1: loc[행 조건, 열 목록]

# ▶ 이렇게 나오면 성공
#      name  salary
#   0   Kim    3200
#   4  Jung    3600
