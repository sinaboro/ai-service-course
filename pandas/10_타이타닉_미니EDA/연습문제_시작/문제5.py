# 문제 5. [도전] data/titanic_clean.csv 에서 12세 이하는 "어린이", 그 외는 "어른" 인 Who 열을 만들고, 성별 × Who 생존율(%) 피벗 표를 출력하세요. 그리고 생존율이 가장 높은 그룹과 가장 낮은 그룹을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # np.where 를 쓰려고 (조건이 맞으면 A, 아니면 B)
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: (여기에 코드를 써 보세요)

# TODO 2: 그룹별 생존율을 한 줄 Series 로 → 가장 큰 · 작은 것의 이름(성별, Who)

# ▶ 이렇게 나오면 성공
#   Who       어른   어린이
#   Sex               
#   female  75.9  59.4
#   male    16.3  56.8
#   가장 높은 그룹: ('female', '어른') 75.9
#   가장 낮은 그룹: ('male', '어른') 16.3
