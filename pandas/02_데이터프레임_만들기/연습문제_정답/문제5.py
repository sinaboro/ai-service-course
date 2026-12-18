# 문제 5. 문제 4의 DataFrame 에서 열 이름을 {"name": "이름", "age": "나이"}로 바꾸고, 이름 열을 인덱스로 만들어 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame([
    {"name": "Kim", "age": 25},
    {"name": "Lee", "age": 31},
    {"name": "Park", "age": 28},
])

df = df.rename(columns={"name": "이름", "age": "나이"})  # {옛 이름: 새 이름}
df = df.set_index("이름")                                 # 이름 열을 행 라벨로
print(df)
