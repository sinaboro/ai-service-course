# 문제 2. GET /bmi?height=175&weight=70처럼 키(cm)와 몸무게(kg)를 쿼리로 받아 BMI(소수 1자리)를 돌려주는 API를 만드세요. (BMI = 몸무게 ÷ (키/100)²)

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.get("/bmi")                                # 주소에 빈칸이 없으면 쿼리로 받아요
def bmi(height: float, weight: float):          # ?height=..&weight=.. 를 숫자로
    # TODO 1: ① 키를 100 으로 나눠 m 로 바꾼 뒤 문제의 공식으로 BMI 를 계산해요
    #         ② {"height": ..., "weight": ..., "bmi": ...} 사전을 return 해요 (bmi 는 round(값, 1) 로 소수 1자리)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 2: ① client.get("/bmi", params={"height": 175, "weight": 70}) 으로 요청을 보내요 (params 가 ?height=175&weight=70 을 만들어 줘요)
#         ② 응답에 .json() 을 붙여 출력해요

# ▶ 이렇게 나오면 성공
#   {'height': 175.0, 'weight': 70.0, 'bmi': 22.9}
