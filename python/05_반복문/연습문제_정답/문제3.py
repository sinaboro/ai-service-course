# 문제 3. while을 이용해 2를 계속 곱해서 1000을 처음으로 넘는 값과 곱한 횟수를 출력하세요.

value = 1
count = 0
while value <= 1000:
    value *= 2                                  # 2를 곱해서 다시 저장
    count += 1                                  # 곱한 횟수 1 늘리기
print(f"2를 {count}번 곱하면 {value}")          # 반복이 끝난 뒤 = 처음 1000을 넘은 때
