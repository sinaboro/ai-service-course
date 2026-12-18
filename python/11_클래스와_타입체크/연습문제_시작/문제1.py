# 문제 1. describe(x) 함수를 만들어 x가 bool이면 "불", int면 "정수", float면 "실수", str면 "문자열", 그 밖에는 "기타"를 반환하세요. [True, 7, 2.5, "a", None]로 테스트하세요.

def describe(x):
    # TODO 1: bool 을 먼저 봐야 해요 (True 도 int)
    #         정수
    #         소수점이 있는 수
    #         실수
    #         글자
    #         문자열
    #         위 어디에도 아니면
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 2: 값을 하나씩 검사
#         !r = 따옴표까지 보이게

# ▶ 이렇게 나오면 성공
#   True → 불
#   7 → 정수
#   2.5 → 실수
#   'a' → 문자열
#   None → 기타
