# 문제 1. 메모장 API 에 "글자로 검색" 기능을 더하세요.
#        GET /search?keyword=우유 → keyword 가 들어간 메모만 리스트로 돌려주기
# 실행: 이 폴더에서  uvicorn 문제1:app --reload  →  /docs 에서 메모를 몇 개 만든 뒤 /search 시험
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요


class MemoIn(BaseModel):                        # 받을 본문 모양
    text: str = Field(min_length=1, max_length=100)   # 1 ~ 100글자


memos = {}                                      # {번호: 글} 메모 저장소
next_id = 1                                     # 다음 메모 번호


@app.post("/memos", status_code=201)            # 만들기 성공 = 201
def create_memo(memo: MemoIn):                  # 본문 → MemoIn
    global next_id  # 함수 밖 변수 next_id 를 바꾸겠다는 선언
    memos[next_id] = memo.text                  # 저장
    result = {"id": next_id, "text": memo.text}   # 돌려줄 결과
    next_id += 1                                # 다음 번호 준비
    return result                               # 만든 메모


# 새로 만든 검색 기능: keyword 가 들어간 메모만 골라 담기


# ↑ 여기까지는 메모장 API 의 '메모 만들기' 부분이에요 (ex01_memo.py 와 같아요).
# TODO 1: GET /search 주소를 만들고, 쿼리로 keyword 를 받아요
# TODO 2: memos 를 하나씩 보며 keyword 가 들어간 메모만 {"id": 번호, "text": 글} 모양으로 모아요
# TODO 3: 모은 리스트를 return 해요
