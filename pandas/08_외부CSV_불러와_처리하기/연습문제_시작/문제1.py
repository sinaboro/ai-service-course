# 문제 1. data/students.csv를 읽어 수학 점수가 80점 이상인 학생의 이름과 수학 점수를 점수 높은 순으로 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, data 폴더는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 1-2절)
DATA = Path(__file__).parent.parent / "data"
# TODO 1: (여기에 코드를 써 보세요)

df = pd.read_csv(DATA / "students.csv")
# TODO 2: (여기에 코드를 써 보세요)

# ▶ 이렇게 나오면 성공
#        이름  수학
#   1  이서연    95
#   3  최유진    92
#   6  윤서아    91
#   5  강하늘    85
#   2  박지훈    80
