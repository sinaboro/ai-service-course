# 문제 2. Rectangle(width, height) 클래스를 만들되, 두 값이 int 또는 float가 아니면 TypeError, 0 이하면 ValueError를 발생시키세요. (3, 4), ("3", 4), (3, -1)로 테스트하세요.

class Rectangle:
    def __init__(self, width, height):
        # TODO 1: ① width 와 height 를 for 로 하나씩 검사해요
        #         ② int 나 float 가 아니면 raise TypeError("width, height 는 숫자여야 해요") (bool 도 막으면 더 좋아요)
        #         ③ 0 이하이면 raise ValueError("width, height 는 0보다 커야 해요")
        #         ④ 검사를 모두 통과한 뒤에 self.width, self.height 에 저장해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 넓이 메서드
        # TODO 2: 가로 × 세로를 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 3: ① for 로 (3, 4), ("3", 4), (3, -1) 을 하나씩 꺼내요
#         ② try: Rectangle(*args) 로 객체를 만들어 넓이를 출력해요 (*args 는 튜플을 풀어 두 값으로 넣어요)
#         ③ except (TypeError, ValueError) as e: 오류 이름 type(e).__name__ 과 내용 e 를 출력해요

# ▶ 이렇게 나오면 성공
#   넓이: 12
#   TypeError: width, height 는 숫자여야 해요
#   ValueError: width, height 는 0보다 커야 해요
