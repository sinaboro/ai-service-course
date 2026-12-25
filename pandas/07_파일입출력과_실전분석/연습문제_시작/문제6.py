# 문제 6. [도전] 매장 × 카테고리 매출 피벗 표를 만들고 매장별 합계 열 total 을 더한 뒤, 엑셀에서 한글이 깨지지 않게 cafe_report.csv 로 저장하고 다시 읽어 출력하세요. (qty 빈 값은 0)

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv")
# TODO 1: ① qty 의 빈 값을 0 으로 채워 정수로 바꾸고, qty × price 로 amount 열을 만들어요
#         ② pivot_table 로 행 store, 열 category, 값 amount 합계인 표 pt 를 만들어요 (빈 칸은 fill_value=0)

# TODO 2: pt.sum(axis=1) 로 가로 합계(매장별 합계)를 구해 pt["total"] 열에 넣어요

# TODO 3: ① 저장할 경로를 만들어요: Path(__file__).parent / "cafe_report.csv"
#         ② pt.to_csv(경로, encoding="utf-8-sig") 로 저장해요 (utf-8-sig 여야 엑셀에서 한글이 안 깨져요)
#         ③ pd.read_csv 로 다시 읽어 출력해요

# ▶ 이렇게 나오면 성공
#        store  Dessert   Drink   total
#   0  Gangnam    32000  141500  173500
#   1  Hongdae    38000  110000  148000
#   2   Jamsil        0   88500   88500
