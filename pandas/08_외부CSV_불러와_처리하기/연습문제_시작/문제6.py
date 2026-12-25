# 문제 6. data/survey_messy.csv 를 읽어 열 이름의 앞뒤 공백을 없애고, 지역 값의 공백도 없앤 뒤 지역별 응답자 수를 출력하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"

df = pd.read_csv(DATA / "survey_messy.csv")
# TODO 1: df.columns.tolist() 로 정리하기 전 열 이름을 출력해요 (' 나이 ' 처럼 공백이 붙은 것을 눈으로 확인)

# TODO 2: ① df.columns.str.strip() 으로 열 이름의 앞뒤 공백을 없애 다시 df.columns 에 넣어요
#         ② 지역 열도 .str.strip() 으로 값의 앞뒤 공백을 없애 다시 넣어요
#         ③ 지역 열에 .value_counts() 를 써서 지역별 응답자 수를 출력해요

# ▶ 이렇게 나오면 성공
#   ['응답자 ', ' 나이 ', '성별', '만족도', '지역 ', '구매금액']
#   지역
#   서울    3
#   부산    3
#   대구    2
#   Name: count, dtype: int64
