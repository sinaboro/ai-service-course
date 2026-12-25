# 문제 2. 1부터 5까지의 제곱을 한 줄에 하나씩 squares.txt에 저장한 뒤, 다시 읽어서 합계를 출력하세요.

# TODO 1: ① with open("squares.txt", "w", encoding="utf-8") as f: 로 쓰기용 파일을 열어요
#         ② for 로 1부터 5까지 반복하며 제곱을 f.write() 로 써요 (줄을 바꾸려면 끝에 \n)

total = 0                                       # 읽어서 더할 합계
# TODO 2: ① 같은 파일을 "r"(읽기)로 다시 열어요
#         ② for line in f: 로 한 줄씩 읽어 int() 로 바꾼 뒤 total 에 더해요 (line.strip() 은 줄 끝의 \n 을 지워요)
#         ③ "제곱의 합:" 과 total 을 출력해요

# ▶ 이렇게 나오면 성공
#   제곱의 합: 55
