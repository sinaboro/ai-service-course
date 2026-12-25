# 문제 3. Shape 부모 클래스(area()는 0 반환)를 상속받는 Square(한 변)와 Circle(반지름, π=3.14)을 만들고, 리스트에 담아 넓이를 출력하세요.

class Shape:
    def area(self):
        # TODO 1: 넓이를 모르는 부모이므로 0 을 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

class Square(Shape):                            # Shape 를 물려받는 자식 클래스
    def __init__(self, side):                   # 한 변 길이를 받아요
        # TODO 2: 받은 한 변 길이 side 를 self.side 에 저장해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 부모의 area 를 덮어쓰기
        # TODO 3: 정사각형 넓이(한 변 × 한 변)를 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

class Circle(Shape):                            # Shape 를 물려받는 자식 클래스
    def __init__(self, r):                      # 반지름을 받아요
        # TODO 4: 받은 반지름 r 을 self.r 에 저장해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 원 넓이로 덮어쓰기
        # TODO 5: 원 넓이(3.14 × 반지름 × 반지름)를 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 6: ① 한 변 4 인 Square 와 반지름 2 인 Circle 을 리스트 하나에 담아요
#         ② for 로 하나씩 꺼내 area() 를 출력해요 (같은 이름이지만 각자 자기 area 가 실행돼요)

# ▶ 이렇게 나오면 성공
#   16
#   12.56
