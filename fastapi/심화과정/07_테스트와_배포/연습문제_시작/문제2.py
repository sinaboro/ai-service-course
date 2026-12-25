# 문제 2. requirements.txt를 읽어서 주석(#)과 빈 줄을 뺀 패키지 이름만 출력하세요. (>= 앞부분, [standard] 제외)

import re                                          # 정규식: 글자 패턴 찾기 · 나누기
from pathlib import Path                           # 파일 · 폴더 경로를 다루는 도구

# 시작 폴더(연습문제_시작)에서 실행해도 되도록, 이 파일 기준으로 requirements.txt 를 찾아요
REQ = Path(__file__).parent.parent / "serving_project" / "requirements.txt"

names = []                                         # 패키지 이름을 모을 리스트
# TODO 1: ① REQ.read_text(encoding="utf-8").splitlines() 로 한 줄씩 꺼내 반복해요
#         ② .strip() 으로 앞뒤 공백을 없애고, 빈 줄이거나 "#" 으로 시작하면 continue 로 건너뛰어요
#         ③ re.split(r"[\[>=<]", 줄) 로 자른 첫 조각 [0] 을 names 에 append 해요 ([ > = < 중 하나를 만나면 잘라요: "uvicorn[standard]>=0.30" → "uvicorn")
#         ④ 반복이 끝난 뒤 names 를 출력해요

# ▶ 이렇게 나오면 성공
#   ['fastapi', 'uvicorn', 'numpy', 'pydantic', 'pytest', 'httpx2']
