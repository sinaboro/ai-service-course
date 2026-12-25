# 문제 5. [도전] data/titanic_clean.csv 에서 12세 이하는 "어린이", 그 외는 "어른" 인 Who 열을 만들고, 성별 × Who 생존율(%) 피벗 표를 출력하세요. 그리고 생존율이 가장 높은 그룹과 가장 낮은 그룹을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import numpy as np               # np.where 를 쓰려고 (조건이 맞으면 A, 아니면 B)
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "titanic_clean.csv")

# TODO 1: ① np.where(조건, "어린이", "어른") 으로 나이(Age)가 12 이하인지에 따라 Who 열을 만들어요
#         ② pivot_table 로 행 Sex, 열 Who, 값 Survived 평균인 표를 만들고 100 을 곱해 .round(1) 로 출력해요

# TODO 2: ① groupby(["Sex", "Who"]) 로 Survived 평균 × 100 을 구해 rate 에 담아요
#         ② 가장 높은 그룹: rate.idxmax() 와 rate.max(), 가장 낮은 그룹: rate.idxmin() 과 rate.min() 을 출력해요 (값은 소수 1자리로)

# ▶ 이렇게 나오면 성공
#   Who       어른   어린이
#   Sex               
#   female  75.9  59.4
#   male    16.3  56.8
#   가장 높은 그룹: ('female', '어른') 75.9
#   가장 낮은 그룹: ('male', '어른') 16.3
