# 문제 2. 1부터 5까지의 제곱을 한 줄에 하나씩 squares.txt에 저장한 뒤, 다시 읽어서 합계를 출력하세요.

with open("squares.txt", "w", encoding="utf-8") as f:
    for i in range(1, 6):
        f.write(f"{i ** 2}\n")

total = 0                                       # 읽어서 더할 합계
with open("squares.txt", "r", encoding="utf-8") as f:   # "r" = 읽기 모드
    for line in f:                              # 파일을 한 줄씩
        total += int(line.strip())              # "1\n" → strip → "1" → 숫자
print("제곱의 합:", total)                      # 1 + 4 + 9 + 16 + 25
