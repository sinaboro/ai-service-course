# 문제 3. Person 클래스에 age property를 만들어, setter에서 int가 아니면 TypeError, 0 ~ 150 범위가 아니면 ValueError를 발생시키세요. 25로 만든 뒤 "서른", 200, 30을 차례로 대입해 보세요.

class Person:
    def __init__(self, age):
        self.age = age

    @property  # 괄호 없이 p.age 로 읽기
    def age(self):                              # p.age 로 읽을 때
        return self._age                        # _age 에 진짜 값을 보관

    @age.setter  # p.age = 값 을 할 때 실행
    def age(self, value):                       # p.age = 값 으로 넣을 때
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("나이는 int 여야 해요")   # 자료형이 틀림
        if not 0 <= value <= 150:               # 0 ~ 150 밖이면
            raise ValueError("나이는 0 ~ 150 사이여야 해요")   # 범위가 틀림
        self._age = value                       # 검사를 통과해야 저장

p = Person(25)                                  # setter 가 25 를 검사하고 저장
for v in ["서른", 200, 30]:                     # 틀린 값 2개 + 맞는 값 1개
    try:
        p.age = v                               # setter 가 실행돼요
    except (TypeError, ValueError) as e:        # 오류가 나도 프로그램은 계속
        print(f"{type(e).__name__}: {e}")       # 오류 이름: 메시지
print("최종 나이:", p.age)                      # 틀린 값은 저장되지 않아 30
