# 문제 2. ex03_first_server.py 를 참고해 GET /about 에 {"name": 내 이름, "course": "FastAPI"} 를
#        돌려주는 서버를 만들고, 브라우저로 확인하세요.
# 실행: 시작 폴더에서  uvicorn 문제2:app --reload  →  브라우저에서 http://127.0.0.1:8000/about
from fastapi import FastAPI

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

@app.get("/about")
def about():
    # TODO 1: (여기에 코드를 써 보세요)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
