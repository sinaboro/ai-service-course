# 문제 1. n = 15가 3의 배수이면서 5의 배수이면 "FizzBuzz", 3의 배수면 "Fizz", 5의 배수면 "Buzz", 아니면 숫자를 출력하세요.

n = 15
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:                                # 위에서 걸러지지 않은 3의 배수
    print("Fizz")                               # 3의 배수만
elif n % 5 == 0:                                # 5의 배수
    print("Buzz")                               # 5의 배수만
else:
    print(n)                                    # 어디에도 안 걸리면 숫자 그대로
