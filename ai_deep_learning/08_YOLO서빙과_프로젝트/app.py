# FloatWatch 서버: 웹 페이지(HTML/CSS/JS) + 탐지 API
import base64
import io  # 메모리를 파일처럼 쓰는 도구 (BytesIO)
import time                                                                   # 시간 재기 · 잠깐 기다리기
from pathlib import Path  # 파일 · 폴더 경로를 다루는 도구

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image  # Pillow: 이미지 열기 · 크기 바꾸기

from detector import detect, draw

# 서버 파일이 있는 폴더 (static 폴더를 찾을 때 기준)
HERE = Path(__file__).parent  # 이 .py 파일이 있는 폴더 (어디서 실행해도 같은 곳)
MAX_BYTES = 5 * 1024 * 1024
# FastAPI 앱 만들기 (uvicorn app:app 의 뒤쪽 app 이 이 변수)
app = FastAPI(title="FloatWatch")

app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")   # 정적 파일


@app.get("/")
def index():
    return FileResponse(HERE / "static" / "index.html")                      # 첫 화면


@app.post("/detect")
async def detect_api(file: UploadFile = File(...), conf: float = Form(0.25)):
    # 1) 사진 종류 검사: PNG · JPG 가 아니면 400 오류
    if file.content_type not in ("image/png", "image/jpeg"):
        raise HTTPException(400, "PNG 또는 JPG 사진만 올릴 수 있어요")
    # 2) 파일 내용을 바이트로 읽고 크기 검사
    data = await file.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "5MB 이하 사진만 올릴 수 있어요")
    try:  # 3) 사진 열기 — 이름만 .png 이고 내용이 깨진 파일이면 except 로 가요
        img = Image.open(io.BytesIO(data)).convert("RGB")  # 바이트 → PIL 이미지 (RGB 3채널)
    except Exception:
        raise HTTPException(400, "사진 파일을 읽을 수 없어요. 다른 사진을 골라 주세요")
    start = time.perf_counter()  # 처리 시간 재기 시작
    boxes = detect(img, conf)
    result = draw(img, boxes)
    seconds = round(time.perf_counter() - start, 3)

    # 4) 결과 그림을 PNG 바이트로 저장
    buf = io.BytesIO()
    result.save(buf, format="PNG")
    image_url = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()   # 이미지를 글자로
    return {"count": len(boxes), "boxes": boxes, "seconds": seconds, "image": image_url}
