# 문제 4. @dataclass로 Score(name: str, points: list[int])를 만들고, __post_init__에서 points의 모든 원소가 0 ~ 100 사이 int인지 검사하세요. Score("A", [90, 80])과 Score("B", [90, "80"])으로 테스트하세요.

from dataclasses import dataclass

@dataclass
class Score:
    name: str                                   # 칸 이름: 자료형
    points: list[int]                           # 정수 목록

    def __post_init__(self):                    # __init__ 바로 뒤에 자동 실행
        # all(...): 점수 하나하나(p)가 "int 이고, bool 이 아니고, 0~100" 인지 모두 확인 → 하나라도 아니면 False
        ok = isinstance(self.points, list) and all(
            isinstance(p, int) and not isinstance(p, bool) and 0 <= p <= 100 for p in self.points
        )
        if not ok:                              # 하나라도 틀리면
            raise TypeError(f"points 의 모든 값은 0~100 사이 int 여야 해요: {self.points!r}")

print(Score("A", [90, 80]))                     # 정상 → 자동 __repr__ 출력
try:
    Score("B", [90, "80"])                      # "80" 은 글자라 오류
except TypeError as e:                          # 오류를 잡아서
    print("TypeError:", e)                      # 메시지 출력
