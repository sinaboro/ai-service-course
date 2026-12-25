# 문제 3. data/population.txt를 읽어 면적이 1,000km² 이상인 시도의 이름과 면적을 출력하세요. (합계 행은 제외)

from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구
import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

# 시작 파일은 "연습문제_시작" 폴더 안에 있고, data 폴더는 한 단계 위(예제 폴더)에 있어요.
# 그래서 이 파일의 위치를 기준으로 경로를 만들어요. (어느 폴더에서 실행해도 동작 — 1-2절)
DATA = Path(__file__).parent.parent / "data"
# TODO 1: (선택) pd.set_option("display.unicode.east_asian_width", True) 를 쓰면 한글 표의 줄이 가지런해져요

# TODO 2: ① 먼저 data/population.txt 를 VS Code 로 열어 모양을 확인해요 (탭으로 나뉨, # 설명 줄, 마지막 합계 줄)
#         ② pd.read_csv 옵션: sep="\t"(탭), comment="#"(설명 줄 건너뛰기), thousands=",", skipfooter=1(마지막 1줄 빼기), engine="python"(skipfooter 를 쓸 때 필요)
#         ③ 면적이 1000 이상인 행의 시도와 면적 열을 출력해요

# ▶ 이렇게 나오면 성공
#      시도    면적
#   2  인천  1067.0
#   3  대구  1499.8
