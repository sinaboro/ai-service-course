# 문제 5. 덕 타이핑으로 area라는 메서드가 있는 객체만 넓이를 더하는 함수 total_area(shapes)를 만드세요. area가 없는 값은 건너뛰세요.

class Square:
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2

class Circle:                                   # Square 와 상속 관계 없음
    def __init__(self, r): self.r = r           # 반지름 저장
    def area(self): return 3.0 * self.r ** 2    # area 메서드만 있으면 돼요

def total_area(shapes):                         # 넓이를 모두 더하는 함수
    total = 0.0                                 # 합계
    for sh in shapes:                           # 하나씩 꺼내서
        if hasattr(sh, "area") and callable(sh.area):   # area 가 있고 부를 수 있으면
            total += sh.area()                  # 넓이 더하기
    return total                                # 합계 돌려주기

print("총 넓이:", total_area([Square(5), Circle(2), "삼각형", 42]))
