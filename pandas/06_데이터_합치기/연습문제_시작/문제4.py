# 문제 4. 학생 표 {"sid": [1, 2, 3, 4], "name": [...]}와 점수 표 {"sid": [1, 2, 4, 5], "score": [...]}를 학생 표 기준(how="left")으로 합치고, 점수가 없는 학생의 이름을 출력하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

students = pd.DataFrame({"sid": [1, 2, 3, 4], "name": ["민수", "서연", "지훈", "하은"]})
scores = pd.DataFrame({"sid": [1, 2, 4, 5], "score": [88, 92, 75, 60]})   # 3번은 점수 없음, 5번은 명단에 없음

# TODO 1: ① students.merge(scores, on="sid", how="left") 로 합쳐 merged 에 담고 출력해요 (left 는 왼쪽 학생 표의 행을 모두 남긴다는 뜻)
#         ② score 가 빈 값(.isna())인 행의 name 을 merged.loc[조건, "name"].tolist() 로 꺼내 "점수 없음:" 과 함께 출력해요

# ▶ 이렇게 나오면 성공
#      sid name  score
#   0    1   민수   88.0
#   1    2   서연   92.0
#   2    3   지훈    NaN
#   3    4   하은   75.0
#   점수 없음: ['지훈']
