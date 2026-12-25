# 문제 1. 메모리 딕셔너리로 회원(name, email) 을 저장하는 POST /members(201)와 GET /members/{id}(없으면 404)를 만들고, 만든 뒤 1번과 99번을 조회해 상태 코드를 출력하세요.

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구
from pydantic import BaseModel

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요
MEMBERS: dict[int, dict] = {}                   # {번호: 회원} 저장소 (메모리)

class MemberIn(BaseModel):                      # 받을 회원 모양
    # TODO 1: 칸 두 개를 적어요: name 과 email (모두 str)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.post("/members", status_code=201)          # 만들기 성공 = 201
def create(m: MemberIn):                        # 본문 → MemberIn
    # TODO 2: ① 새 번호를 정해요 (지금 회원 수 len(MEMBERS) + 1)
    #         ② MEMBERS[새 번호] 에 {"id": 새 번호, **m.model_dump()} 를 저장해요 (** 는 받은 name, email 을 펼쳐 넣기)
    #         ③ 저장한 회원을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.get("/members/{member_id}")                # {member_id} = 주소 속 번호
def read(member_id: int):                       # 번호를 숫자로 받기
    # TODO 3: ① member_id 가 MEMBERS 에 없으면 raise HTTPException(404, "회원이 없어요") 로 끝내요
    #         ② 있으면 그 회원을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 4: ① client.post("/members", json={...}) 로 회원을 한 명 만들고 상태 코드를 출력해요 (201)
#         ② client.get("/members/1") 의 상태 코드와 내용을 출력해요 (200)
#         ③ client.get("/members/99") 의 상태 코드와 내용을 출력해요 (404)

# ▶ 이렇게 나오면 성공
#   201
#   200 {'id': 1, 'name': 'kim', 'email': 'kim@test.com'}
#   404 {'detail': '회원이 없어요'}
