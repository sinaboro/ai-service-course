# 문제 3. Shape 부모 클래스(area()는 0 반환)를 상속받는 Square(한 변)와 Circle(반지름, π=3.14)을 만들고, 리스트에 담아 넓이를 출력하세요.

class Shape:
    def area(self):
        return 0

class Square(Shape):                            # Shape 를 물려받는 자식 클래스
    def __init__(self, side):                   # 한 변 길이를 받아요
        self.side = side                        # 객체에 저장

    def area(self):                             # 부모의 area 를 덮어쓰기
        return self.side ** 2                   # 한 변 × 한 변

class Circle(Shape):                            # Shape 를 물려받는 자식 클래스
    def __init__(self, r):                      # 반지름을 받아요
        self.r = r                              # 객체에 저장

    def area(self):                             # 원 넓이로 덮어쓰기
        return 3.14 * self.r ** 2               # 3.14 × 반지름²

for shape in [Square(4), Circle(2)]:            # 종류가 달라도 함께 담을 수 있어요
    print(shape.area())                         # 각자 자기 area 가 실행돼요
