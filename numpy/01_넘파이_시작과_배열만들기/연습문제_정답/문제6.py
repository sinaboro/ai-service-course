# 문제 6. [도전] 문자열 리스트 ["10", "20", "30"]으로 배열을 만들어 dtype 을 확인하고, 정수로 바꿔 합계를 구하세요. 그리고 정수와 실수가 섞인 [1, 2.5, 3] 배열은 dtype 이 무엇이 되는지 출력하세요.

import numpy as np  # 넘파이 (관례적으로 np 라는 별명)

texts = np.array(["10", "20", "30"])
print(texts.dtype)            # <U2 : 글자(유니코드) 2칸짜리 문자열 → 이대로는 더할 수 없어요

numbers = texts.astype(int)   # 글자 "10" → 숫자 10
print(numbers, numbers.sum())

mixed = np.array([1, 2.5, 3])  # 배열은 한 가지 자료형만 → 모두 실수로 맞춰져요
print(mixed, mixed.dtype)
