# 문제 1. JSON 글자 '{"city": "서울", "temp": 21.5, "rain": false}' 를 딕셔너리로 바꾼 뒤,
#        "서울의 기온은 21.5도, 비: 아니요" 처럼 출력하세요. (rain 이 true 면 "예")
import json                                    # JSON 글자 ↔ 파이썬 딕셔너리 바꾸기

text = '{"city": "서울", "temp": 21.5, "rain": false}'
# TODO 1: ① json.loads(text) 로 JSON 글자를 딕셔너리로 바꿔 weather 에 담아요 (false 는 파이썬의 False 가 돼요)
#         ② weather["rain"] 이 True 면 "예", False 면 "아니요" 를 rain 에 담아요 (값1 if 조건 else 값2)
#         ③ f-string 에 weather["city"], weather["temp"], rain 을 넣어 한 문장으로 출력해요
