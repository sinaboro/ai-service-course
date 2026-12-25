# 문제 3. IT 부서 직원의 평균 연봉을 구하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Jung", "Kang"],
    "dept": ["Sales", "IT", "IT", "HR", "Sales", "IT"],   # 부서
    "age": [23, 31, 27, 35, 29, 41],            # 나이
    "salary": [3200, 4500, 3900, 4100, 3600, 5200],   # 연봉
})

# TODO 1: ① dept 가 "IT" 인 행만 골라 salary 열을 꺼내고 .mean() 으로 평균을 구해요
#         ② f-string 의 :.2f 로 소수 2자리까지 "IT 평균 연봉:" 과 함께 출력해요

# ▶ 이렇게 나오면 성공
#   IT 평균 연봉: 4533.33
