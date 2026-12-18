# 문제 2. Rectangle(width, height) 클래스를 만들되, 두 값이 int 또는 float가 아니면 TypeError, 0 이하면 ValueError를 발생시키세요. (3, 4), ("3", 4), (3, -1)로 테스트하세요.

class Rectangle:
    def __init__(self, width, height):
        # TODO 1: 자료형이 틀림
        #         0 이하이면
        #         값이 틀림
        #         검사를 통과한 값만 저장
        #         높이도 저장
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def area(self):                             # 넓이 메서드
        # TODO 2: 가로 × 세로
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 3: 정상 1개 + 오류 2개
#         *args: 튜플 (3, 4) 를 풀어서 인자 두 개로
#         두 오류를 함께 잡기
#         오류 이름: 메시지

# ▶ 이렇게 나오면 성공
#   넓이: 12
#   TypeError: width, height 는 숫자여야 해요
#   ValueError: width, height 는 0보다 커야 해요
