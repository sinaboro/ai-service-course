# 문제 4. @dataclass로 Score(name: str, points: list[int])를 만들고, __post_init__에서 points의 모든 원소가 0 ~ 100 사이 int인지 검사하세요. Score("A", [90, 80])과 Score("B", [90, "80"])으로 테스트하세요.

from dataclasses import dataclass

@dataclass
class Score:
    # TODO 1: "이름: 자료형" 모양으로 칸 두 개를 적어요 → name 은 str, points 는 list[int]

    def __post_init__(self):                    # __init__ 바로 뒤에 자동 실행
        # all(...): 점수 하나하나(p)가 "int 이고, bool 이 아니고, 0~100" 인지 모두 확인 → 하나라도 아니면 False
        # TODO 2: ① self.points 의 모든 값이 int 이고 0 ~ 100 인지 확인해요 (all(조건 for p in self.points) 를 쓰면 편해요)
        #         ② 하나라도 틀리면 raise TypeError(...) 로 "points 의 모든 값은 0~100 사이 int 여야 해요: 받은 값" 을 알려요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 3: ① Score("A", [90, 80]) 을 만들어 출력해요 (dataclass 가 보기 좋은 모양을 만들어 줘요)
#         ② try 안에서 Score("B", [90, "80"]) 을 만들어요 → "80" 이 글자라서 오류
#         ③ except TypeError as e: "TypeError:" 와 e 를 출력해요

# ▶ 이렇게 나오면 성공
#   Score(name='A', points=[90, 80])
#   TypeError: points 의 모든 값은 0~100 사이 int 여야 해요: [90, '80']
