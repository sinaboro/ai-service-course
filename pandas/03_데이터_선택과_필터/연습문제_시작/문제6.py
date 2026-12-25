# 문제 6. [도전] iloc 으로 3번째 ~ 5번째 직원의 name, age 열(위치 0, 2)만 꺼내 출력하고, query 로 나이가 30 이상이면서 IT 부서가 아닌 직원의 이름을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Jung", "Kang"],
    "dept": ["Sales", "IT", "IT", "HR", "Sales", "IT"],   # 부서
    "age": [23, 31, 27, 35, 29, 41],            # 나이
    "salary": [3200, 4500, 3900, 4100, 3600, 5200],   # 연봉
})

# TODO 1: df.iloc[행 위치, 열 위치] 를 써요: 행은 3번째 ~ 5번째, 열은 [0, 2] → 출력해요 (위치는 0부터라 3번째는 2, 끝 위치는 포함 안 돼요)

# TODO 2: ① df.query("조건") 으로 나이 30 이상이고(and) 부서가 'IT' 가 아닌(!=) 행을 골라요 (조건 안의 글자 값은 작은따옴표로)
#         ② 고른 표의 name 열을 .tolist() 로 출력해요

# ▶ 이렇게 나오면 성공
#      name  age
#   2  Park   27
#   3  Choi   35
#   4  Jung   29
#   ['Choi']
