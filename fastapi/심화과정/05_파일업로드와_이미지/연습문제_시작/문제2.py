# 문제 2. 이미지를 받아 좌우로 뒤집은 이미지를 PNG로 돌려주는 POST /flip을 만들고, 응답의 content-type과 이미지 크기를 출력하세요.

import io                                         # 메모리를 파일처럼 쓰는 도구 (BytesIO)
from pathlib import Path                          # 파일 · 폴더 경로를 다루는 도구

from fastapi import FastAPI, UploadFile
from fastapi.responses import Response          # 글자 · 그림 바이트를 그대로 돌려주는 응답
from fastapi.testclient import TestClient         # 서버를 켜지 않고 코드로 요청을 보내는 도구
from PIL import Image                             # Pillow: 이미지 열기 · 크기 바꾸기

app = FastAPI()                                   # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.post("/flip")                              # POST /flip
async def flip(file: UploadFile):               # 올린 파일을 받아요
    # TODO 1: 바이트 → Pillow 이미지
    #         좌우 뒤집기
    #         메모리 속 빈 파일
    #         PNG 로 저장
    #         PNG 바이트를 그대로 응답
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# 시작 폴더(연습문제_시작)에서 실행해도 되도록, 한 단계 위 장 폴더의 samples 를 찾아요
SAMPLES = Path(__file__).parent.parent / "samples"

client = TestClient(app)                          # 서버를 켜지 않고 코드로 요청 보내기
# TODO 2: 이미지 파일을 바이트(bytes)로 읽기

# ▶ 이렇게 나오면 성공
#   image/png (320, 240)
