# 문제 5. 덕 타이핑으로 area라는 메서드가 있는 객체만 넓이를 더하는 함수 total_area(shapes)를 만드세요. area가 없는 값은 건너뛰세요.

class Square:
    # TODO 1: 한 변 길이 s 를 받아 self.s 에 저장하는 __init__ 메서드를 만들어요 (def __init__(self, s): …)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
    # TODO 2: 한 변의 제곱을 return 하는 area 메서드를 만들어요 (def area(self): …)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

class Circle:                                   # Square 와 상속 관계 없음
    # TODO 3: 반지름 r 을 받아 self.r 에 저장하는 __init__ 메서드를 만들어요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요
    # TODO 4: 3.0 × 반지름의 제곱을 return 하는 area 메서드를 만들어요 (상속하지 않아도 area 만 있으면 돼요)
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

def total_area(shapes):                         # 넓이를 모두 더하는 함수
    # TODO 5: ① total 을 0.0 으로 시작해요
    #         ② for 로 shapes 를 하나씩 꺼내요
    #         ③ hasattr(sh, "area") 로 area 가 있는지 확인하고, 있을 때만 sh.area() 를 total 에 더해요
    #         ④ 반복이 끝나면 total 을 return 해요
    pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 6: ① total_area 에 [Square(5), Circle(2), "삼각형", 42] 를 넣어 불러요
#         ② "총 넓이:" 와 함께 결과를 출력해요

# ▶ 이렇게 나오면 성공
#   총 넓이: 37.0
