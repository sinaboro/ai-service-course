# 문제 6. [도전] {"name": [" kim", "LEE ", "park"], "phone": ["010-1234-5678", "010 9876 5432", "01055556666"]}에서 이름은 앞뒤 공백을 없애고 첫 글자만 대문자로, 전화번호는 "010-1234-5678" 모양으로 통일하세요.

import pandas as pd  # 판다스 (관례적으로 pd 라는 별명)

df = pd.DataFrame({"name": [" kim", "LEE ", "park"],
                   "phone": ["010-1234-5678", "010 9876 5432", "01055556666"]})

# .str 로 글자 함수를 열 전체에: strip(앞뒤 공백 없애기) → title(첫 글자만 대문자)
df["name"] = df["name"].str.strip().str.title()

# 숫자가 아닌 글자(\D)를 모두 지워서 숫자 11자리만 남겨요
digits = df["phone"].str.replace(r"\D", "", regex=True)
# 앞 3자리 - 가운데 4자리 - 뒤 4자리로 다시 이어 붙여요
df["phone"] = digits.apply(lambda d: d[:3] + "-" + d[3:7] + "-" + d[7:])
print(df)
