# 문제 3. Shape 부모 클래스(area()는 0 반환)를 상속받는 Square(한 변)와 Circle(반지름, π=3.14)을 만들고, 리스트에 담아 넓이를 출력하세요.

class Shape:
    def area(self):
        # TODO 1: (여기에 코드를 써 보세요)
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

class Square(Shape):                            # Shape 를 물려받는 자식 클래스
    def __init__(self, side):                   # 한 변 길이를 받아요
        # TODO 2: 객체에 저장
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 부모의 area 를 덮어쓰기
        # TODO 3: 한 변 × 한 변
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

class Circle(Shape):                            # Shape 를 물려받는 자식 클래스
    def __init__(self, r):                      # 반지름을 받아요
        # TODO 4: 객체에 저장
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 원 넓이로 덮어쓰기
        # TODO 5: 3.14 × 반지름²
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 6: 종류가 달라도 함께 담을 수 있어요
#         각자 자기 area 가 실행돼요

# ▶ 이렇게 나오면 성공
#   16
#   12.56
