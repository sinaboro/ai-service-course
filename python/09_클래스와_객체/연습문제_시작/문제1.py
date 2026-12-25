# 문제 1. Rectangle 클래스를 만들어 가로·세로를 받고, area()(넓이)와 perimeter()(둘레) 메서드를 만드세요. 가로 4, 세로 5로 테스트하세요.

class Rectangle:
    def __init__(self, width, height):
        # TODO 1: 받은 width 와 height 를 self.width, self.height 에 저장해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 넓이 메서드
        # TODO 2: 저장해 둔 self.width 와 self.height 를 곱한 넓이를 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def perimeter(self):                        # 둘레 메서드
        # TODO 3: 가로와 세로를 더한 값의 2배(둘레)를 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 4: ① Rectangle 에 4 와 5 를 넣어 객체 r 을 만들어요
#         ② r.area() 를 불러 "넓이:" 와 함께 출력해요
#         ③ r.perimeter() 를 불러 "둘레:" 와 함께 출력해요

# ▶ 이렇게 나오면 성공
#   넓이: 20
#   둘레: 18
