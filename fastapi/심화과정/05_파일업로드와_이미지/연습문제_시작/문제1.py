# 문제 1. 업로드한 이미지의 평균 밝기(흑백으로 바꾼 뒤 0 ~ 255 평균, 소수 1자리)를 돌려주는 POST /brightness를 만들고 samples/digit_one.png로 시험하세요.

import io                                         # 메모리를 파일처럼 쓰는 도구 (BytesIO)
from pathlib import Path                          # 파일 · 폴더 경로를 다루는 도구

import numpy as np                                # 넘파이 (관례적으로 np 라는 별명)
from fastapi import FastAPI, UploadFile
from fastapi.testclient import TestClient         # 서버를 켜지 않고 코드로 요청을 보내는 도구
from PIL import Image                             # Pillow: 이미지 열기 · 크기 바꾸기

app = FastAPI()                                   # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.post("/brightness")
async def brightness(file: UploadFile):
    # TODO 1: ① await file.read() 로 올린 파일을 바이트로 읽어요
    #         ② Image.open(io.BytesIO(바이트)).convert("L") 로 열면서 흑백으로 바꿔요
    #         ③ np.asarray(이미지).mean() 으로 평균 밝기를 구해요
    #         ④ {"filename": file.filename, "brightness": 소수 1자리 값} 을 return 해요 (float() 으로 감싼 뒤 round)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# 시작 폴더(연습문제_시작)에서 실행해도 되도록, 한 단계 위 장 폴더의 samples 를 찾아요
SAMPLES = Path(__file__).parent.parent / "samples"

client = TestClient(app)                          # 서버를 켜지 않고 코드로 요청 보내기
# TODO 2: ① (SAMPLES / "digit_one.png").read_bytes() 로 파일을 바이트로 읽어요
#         ② client.post("/brightness", files={"file": ("digit_one.png", 바이트, "image/png")}) 로 보내고 .json() 을 출력해요

# ▶ 이렇게 나오면 성공
#   {'filename': 'digit_one.png', 'brightness': 27.9}
