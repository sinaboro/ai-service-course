# 문제 4. 학생 표 {"sid": [1, 2, 3, 4], "name": [...]}와 점수 표 {"sid": [1, 2, 4, 5], "score": [...]}를 학생 표 기준(how="left")으로 합치고, 점수가 없는 학생의 이름을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

students = pd.DataFrame({"sid": [1, 2, 3, 4], "name": ["민수", "서연", "지훈", "하은"]})
scores = pd.DataFrame({"sid": [1, 2, 4, 5], "score": [88, 92, 75, 60]})   # 3번은 점수 없음, 5번은 명단에 없음

merged = students.merge(scores, on="sid", how="left")   # 왼쪽(학생) 표의 행은 모두 남겨요
print(merged)
print("점수 없음:", merged.loc[merged["score"].isna(), "name"].tolist())
