# 문제 6. [도전] 매장 × 카테고리 매출 피벗 표를 만들고 매장별 합계 열 total 을 더한 뒤, 엑셀에서 한글이 깨지지 않게 cafe_report.csv 로 저장하고 다시 읽어 출력하세요. (qty 빈 값은 0)

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv")
# TODO 1: (여기에 코드를 써 보세요)

# TODO 2: axis=1: 가로로 더하기 → 매장마다 합계

# TODO 3: utf-8-sig: 엑셀이 한글을 바로 알아보게 하는 저장 방식
#         인덱스(store)도 함께 저장돼요

# ▶ 이렇게 나오면 성공
#        store  Dessert   Drink   total
#   0  Gangnam    32000  141500  173500
#   1  Hongdae    38000  110000  148000
#   2   Jamsil        0   88500   88500
