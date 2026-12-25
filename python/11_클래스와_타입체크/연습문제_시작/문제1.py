# 문제 1. describe(x) 함수를 만들어 x가 bool이면 "불", int면 "정수", float면 "실수", str면 "문자열", 그 밖에는 "기타"를 반환하세요. [True, 7, 2.5, "a", None]로 테스트하세요.

def describe(x):
    # TODO 1: ① isinstance(x, 자료형) 으로 하나씩 검사해 맞는 글자를 return 해요
    #         ② bool 을 맨 먼저 검사해요 → "불" (True 는 int 로도 통과해서 순서가 중요해요)
    #         ③ 이어서 int → "정수", float → "실수", str → "문자열"
    #         ④ 어디에도 안 걸리면 "기타" 를 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 2: ① for 로 [True, 7, 2.5, "a", None] 을 하나씩 꺼내요
#         ② f-string 으로 "값 → 결과" 를 출력해요 ({v!r} 로 쓰면 글자의 따옴표까지 보여요)

# ▶ 이렇게 나오면 성공
#   True → 불
#   7 → 정수
#   2.5 → 실수
#   'a' → 문자열
#   None → 기타
