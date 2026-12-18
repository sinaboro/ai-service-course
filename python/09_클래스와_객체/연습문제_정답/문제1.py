# 문제 1. Rectangle 클래스를 만들어 가로·세로를 받고, area()(넓이)와 perimeter()(둘레) 메서드를 만드세요. 가로 4, 세로 5로 테스트하세요.

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height                    # 받은 값을 객체에 저장

    def area(self):                             # 넓이 메서드
        return self.width * self.height         # 가로 × 세로

    def perimeter(self):                        # 둘레 메서드
        return 2 * (self.width + self.height)   # (가로 + 세로) × 2

r = Rectangle(4, 5)                             # 객체 만들기 → __init__ 실행
print("넓이:", r.area())                        # r.area() = 넓이 메서드 부르기
print("둘레:", r.perimeter())                   # 둘레 메서드 부르기
