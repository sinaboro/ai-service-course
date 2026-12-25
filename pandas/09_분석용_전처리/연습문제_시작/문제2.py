# 문제 2. data/members.csv 의 spend("12,000원" 모양 글자)를 숫자로 바꾸세요. 숫자로 못 바꾸는 "없음" 은 빈 값으로 두고, 빈 값 개수와 평균 구매액(정수)을 출력하세요.

from pathlib import Path         # 파일 · 폴더 경로를 다루는 도구
import pandas as pd              # 판다스 (관례적으로 pd 라는 별명)

# data 폴더는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "members.csv")

# TODO 1: ① spend 열에 .str.replace(",", "") 와 .str.replace("원", "") 를 이어 써서 쉼표와 "원" 을 지워요
#         ② pd.to_numeric(글자 열, errors="coerce") 로 숫자로 바꿔 다시 spend 에 넣어요 ("없음" 처럼 못 바꾸는 값은 빈 값이 돼요)
#         ③ 빈 값 개수 .isna().sum() 을 출력해요
#         ④ 평균 .mean() 을 round() 로 반올림해 출력해요 (빈 값은 빼고 계산돼요)

# ▶ 이렇게 나오면 성공
#   빈 값: 2
#   평균 구매액: 89218
