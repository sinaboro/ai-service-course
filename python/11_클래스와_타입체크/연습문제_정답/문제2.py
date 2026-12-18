# 문제 2. Rectangle(width, height) 클래스를 만들되, 두 값이 int 또는 float가 아니면 TypeError, 0 이하면 ValueError를 발생시키세요. (3, 4), ("3", 4), (3, -1)로 테스트하세요.

class Rectangle:
    def __init__(self, width, height):
        for v in (width, height):
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                raise TypeError("width, height 는 숫자여야 해요")   # 자료형이 틀림
            if v <= 0:                          # 0 이하이면
                raise ValueError("width, height 는 0보다 커야 해요")   # 값이 틀림
        self.width = width                      # 검사를 통과한 값만 저장
        self.height = height                    # 높이도 저장

    def area(self):                             # 넓이 메서드
        return self.width * self.height         # 가로 × 세로

for args in [(3, 4), ("3", 4), (3, -1)]:        # 정상 1개 + 오류 2개
    try:
        print("넓이:", Rectangle(*args).area())  # *args: 튜플 (3, 4) 를 풀어서 인자 두 개로
    except (TypeError, ValueError) as e:        # 두 오류를 함께 잡기
        print(f"{type(e).__name__}: {e}")       # 오류 이름: 메시지
