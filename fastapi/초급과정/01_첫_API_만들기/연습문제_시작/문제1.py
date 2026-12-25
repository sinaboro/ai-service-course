# 문제 1. 주소 /gugudan/{dan} 으로 단(dan)을 받아 그 단의 구구단 9줄을 리스트로 돌려주세요.
#        예) /gugudan/3 → {"dan": 3, "result": ["3 x 1 = 3", ..., "3 x 9 = 27"]}
# 실행: 이 폴더에서  uvicorn 문제1:app --reload  →  브라우저에서 /gugudan/3
from fastapi import FastAPI

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.get("/gugudan/{dan}")
def gugudan(dan: int):
    # TODO 1: ① range 로 1부터 9까지 반복하며 "3 x 1 = 3" 모양의 글자 9개를 리스트로 모아요 (f-string 과 컴프리헨션)
    #         ② {"dan": dan, "result": 리스트} 를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
