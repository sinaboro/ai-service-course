# 문제 2. Book 클래스에 제목과 가격을 저장하고, __str__로 print(책) 하면 "《제목》 15,000원"처럼 나오게 하세요.

class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price                      # 받은 값을 객체에 저장

    def __str__(self):                          # print(객체) 할 때 보여 줄 글자
        return f"《{self.title}》 {self.price:,}원"   # :, = 세 자리마다 쉼표

print(Book("파이썬 첫걸음", 15000))             # print 가 __str__ 을 불러요
