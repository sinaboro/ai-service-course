# 문제 5. date 열을 날짜로 읽어서 요일별 총 판매 수량을 구하세요. (qty 빈 값은 0)

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# cafe_sales.csv 는 한 단계 위(예제 폴더)에 있어요 → 이 파일 위치 기준으로 경로 만들기
HERE = Path(__file__).parent.parent

df = pd.read_csv(HERE / "cafe_sales.csv", parse_dates=["date"])   # date 열을 날짜형으로
df["qty"] = df["qty"].fillna(0).astype(int)
df["weekday"] = df["date"].dt.day_name()      # Monday, Tuesday ... 요일 이름
print(df.groupby("weekday")["qty"].sum())
