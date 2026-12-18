# 문제 2. GET /bmi?height=175&weight=70처럼 키(cm)와 몸무게(kg)를 쿼리로 받아 BMI(소수 1자리)를 돌려주는 API를 만드세요. (BMI = 몸무게 ÷ (키/100)²)

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요


@app.get("/bmi")                                # 주소에 빈칸이 없으면 쿼리로 받아요
def bmi(height: float, weight: float):          # ?height=..&weight=.. 를 숫자로
    value = weight / (height / 100) ** 2        # BMI = 몸무게 ÷ (키 m)²
    return {"height": height, "weight": weight, "bmi": round(value, 1)}   # 소수 첫째 자리까지


client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
print(client.get("/bmi", params={"height": 175, "weight": 70}).json())
