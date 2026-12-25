# 문제 2. Book 클래스에 제목과 가격을 저장하고, __str__로 print(책) 하면 "《제목》 15,000원"처럼 나오게 하세요.

class Book:
    def __init__(self, title, price):
        # TODO 1: 받은 title 과 price 를 self.title, self.price 에 저장해요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

    def __str__(self):                          # print(객체) 할 때 보여 줄 글자
        # TODO 2: ① f-string 으로 "《제목》 15,000원" 모양의 글자를 만들어 return 해요 (print 가 아니라 return)
        #         ② 가격에는 :, 를 붙여 세 자리마다 쉼표를 찍어요
        pass  # ← TODO 를 다 쓰면 이 줄은 지워요

# TODO 3: 제목 "파이썬 첫걸음", 가격 15000 으로 Book 객체를 만들어 print() 에 넣어요 → __str__ 이 저절로 불려요

# ▶ 이렇게 나오면 성공
#   《파이썬 첫걸음》 15,000원
