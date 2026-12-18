# 문제 3. Person 클래스에 age property를 만들어, setter에서 int가 아니면 TypeError, 0 ~ 150 범위가 아니면 ValueError를 발생시키세요. 25로 만든 뒤 "서른", 200, 30을 차례로 대입해 보세요.

class Person:
    def __init__(self, age):
        # TODO 1: (여기에 코드를 써 보세요)
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    @property  # 괄호 없이 p.age 로 읽기
    def age(self):                              # p.age 로 읽을 때
        # TODO 2: _age 에 진짜 값을 보관
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    @age.setter  # p.age = 값 을 할 때 실행
    def age(self, value):                       # p.age = 값 으로 넣을 때
        # TODO 3: 자료형이 틀림
        #         0 ~ 150 밖이면
        #         범위가 틀림
        #         검사를 통과해야 저장
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 4: setter 가 25 를 검사하고 저장
#         틀린 값 2개 + 맞는 값 1개
#         setter 가 실행돼요
#         오류가 나도 프로그램은 계속
#         오류 이름: 메시지
#         틀린 값은 저장되지 않아 30

# ▶ 이렇게 나오면 성공
#   TypeError: 나이는 int 여야 해요
#   ValueError: 나이는 0 ~ 150 사이여야 해요
#   최종 나이: 30
