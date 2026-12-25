# 문제 3. Signup 모델에 password와 password_confirm을 받고, 두 값이 다르면 오류가 나도록 model_validator를 만드세요. 다른 값을 보냈을 때 오류 메시지(msg)를 출력하세요.

from fastapi import FastAPI
from fastapi.testclient import TestClient  # 서버를 켜지 않고 코드로 요청을 보내는 도구
from pydantic import BaseModel, model_validator

app = FastAPI()  # 앱(서버) 만들기 — uvicorn 이 이 app 을 실행해요

class Signup(BaseModel):                        # 회원 가입 요청 모양
    # TODO 1: 칸 세 개를 적어요: username, password, password_confirm (모두 str)

    @model_validator(mode="after")         # mode="after": 필드 검사가 다 끝난 뒤 모델 전체를 보고 검사
    def same_password(self):                    # 두 칸을 함께 비교하는 검사
        # TODO 2: ① self.password 와 self.password_confirm 이 다르면 raise ValueError("비밀번호가 서로 달라요") 로 거절해요
        #         ② 같으면 return self 로 모델을 그대로 돌려줘요 (이 줄을 빠뜨리면 값이 사라져요)
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

@app.post("/signup")                            # POST /signup
def signup(s: Signup):                          # 검사를 통과해야 여기 들어와요
    # TODO 3: {"username": ...} 만 return 해요 (비밀번호는 응답에 넣지 않아요)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

client = TestClient(app)  # app 에 요청을 보내는 "코드 속 브라우저"
# TODO 4: ① 두 비밀번호를 다르게 적어 client.post("/signup", json={...}) 로 보내요
#         ② 응답 .json() 에서 ["detail"][0]["msg"] 로 첫 오류 메시지를 꺼내 출력해요

# ▶ 이렇게 나오면 성공
#   Value error, 비밀번호가 서로 달라요
