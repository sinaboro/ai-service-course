# 문제 2. data/sales_excel_cp949.csv를 읽어 지점별 판매 수량 합계를 구하세요.

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, data 폴더는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 1-2절)
DATA = Path(__file__).parent.parent / "data"
# TODO 1: (선택) pd.set_option("display.unicode.east_asian_width", True) 를 쓰면 한글 표의 줄이 가지런해져요

# TODO 2: ① pd.read_csv 로 DATA / "sales_excel_cp949.csv" 를 읽어요. 옵션 두 개가 필요해요: encoding="cp949"(엑셀이 저장한 한글), thousands=","("1,200" 을 숫자로)
#         ② 지점별 수량 합계를 groupby 로 구해 출력해요

# ▶ 이렇게 나오면 성공
#   지점
#   강남점    260
#   잠실점    205
#   홍대점    197
#   Name: 수량, dtype: int64
