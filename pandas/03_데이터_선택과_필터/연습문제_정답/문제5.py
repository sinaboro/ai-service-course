# 문제 5. 연봉이 3500 이상 4500 이하인 직원을 between 으로 골라 이름과 연봉을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Jung", "Kang"],
    "dept": ["Sales", "IT", "IT", "HR", "Sales", "IT"],   # 부서
    "age": [23, 31, 27, 35, 29, 41],            # 나이
    "salary": [3200, 4500, 3900, 4100, 3600, 5200],   # 연봉
})

mask = df["salary"].between(3500, 4500)   # 양 끝 값도 포함 (3500 이상 4500 이하)
print(df.loc[mask, ["name", "salary"]])
