# 문제 4. @dataclass로 Score(name: str, points: list[int])를 만들고, __post_init__에서 points의 모든 원소가 0 ~ 100 사이 int인지 검사하세요. Score("A", [90, 80])과 Score("B", [90, "80"])으로 테스트하세요.

from dataclasses import dataclass

@dataclass
class Score:
    # TODO 1: 칸 이름: 자료형
    #         정수 목록

    def __post_init__(self):                    # __init__ 바로 뒤에 자동 실행
        # all(...): 점수 하나하나(p)가 "int 이고, bool 이 아니고, 0~100" 인지 모두 확인 → 하나라도 아니면 False
        # TODO 2: 하나라도 틀리면
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 3: 정상 → 자동 __repr__ 출력
#         "80" 은 글자라 오류
#         오류를 잡아서
#         메시지 출력

# ▶ 이렇게 나오면 성공
#   Score(name='A', points=[90, 80])
#   TypeError: points 의 모든 값은 0~100 사이 int 여야 해요: [90, '80']
