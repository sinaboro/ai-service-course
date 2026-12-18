# 문제 1. 리스트 data = ["10", "abc", "30", "4.5", "20"]에서 정수로 바꿀 수 있는 값만 더하세요. 바꿀 수 없으면 "건너뜀: 값"을 출력하세요.

data = ["10", "abc", "30", "4.5", "20"]
total = 0
for d in data:
    try:
        total += int(d)                         # "abc" · "4.5" 는 여기서 오류
    except ValueError:                          # int() 로 못 바꾸면 이리로
        print("건너뜀:", d)                     # 건너뛰고 다음 값으로
print("합계:", total)                           # 반복이 끝난 뒤 합계
