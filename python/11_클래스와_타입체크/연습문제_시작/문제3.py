# 문제 3. Person 클래스에 age property를 만들어, setter에서 int가 아니면 TypeError, 0 ~ 150 범위가 아니면 ValueError를 발생시키세요. 25로 만든 뒤 "서른", 200, 30을 차례로 대입해 보세요.

class Person:
    def __init__(self, age):
        # TODO 1: self.age = age 로 저장해요 (밑줄 없이! 그래야 아래 setter 가 실행돼 값을 검사해요)
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    @property  # 괄호 없이 p.age 로 읽기
    def age(self):                              # p.age 로 읽을 때
        # TODO 2: 진짜 값을 보관하는 self._age 를 return 해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    @age.setter  # p.age = 값 을 할 때 실행
    def age(self, value):                       # p.age = 값 으로 넣을 때
        # TODO 3: ① value 가 int 가 아니면 raise TypeError("나이는 int 여야 해요")
        #         ② 0 ~ 150 밖이면 raise ValueError("나이는 0 ~ 150 사이여야 해요")
        #         ③ 통과한 값만 self._age 에 저장해요 (여기서 self.age 라고 쓰면 setter 가 끝없이 불려요)
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 4: ① 나이 25 로 Person 객체 p 를 만들어요
#         ② for 로 "서른", 200, 30 을 하나씩 p.age 에 대입해요
#         ③ try / except 로 오류를 잡아 "오류 이름: 내용" 을 출력해요
#         ④ 마지막에 "최종 나이:" 와 p.age 를 출력해요 (틀린 값은 저장되지 않았어요)

# ▶ 이렇게 나오면 성공
#   TypeError: 나이는 int 여야 해요
#   ValueError: 나이는 0 ~ 150 사이여야 해요
#   최종 나이: 30
