# 문제 2. 쿼리로 키(height, cm)와 몸무게(weight, kg)를 받아 BMI 를 소수 1자리로 돌려주세요.
#        예) /bmi?height=175&weight=70 → {"bmi": 22.9}
#        BMI = 몸무게 ÷ (키 ÷ 100)²
# 실행: 이 폴더에서  uvicorn 문제2:app --reload  →  브라우저에서 /bmi?height=175&weight=70
from fastapi import FastAPI

app = FastAPI()                              # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.get("/bmi")
def bmi(height: float, weight: float):       # float: 소수점이 있는 숫자도 받기
    # TODO 1: ① 문제의 공식으로 BMI 를 계산해 변수에 담아요 (키는 100 으로 나눠 m 로 바꾸고 제곱)
    #         ② round(값, 1) 로 소수 1자리로 만들어 "bmi" 에 넣은 딕셔너리를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
