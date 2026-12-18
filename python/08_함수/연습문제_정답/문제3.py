# 문제 3. greet(name, lang="ko") 함수를 만들어 lang이 "ko"면 "안녕, 이름", "en"이면 "Hello, 이름"을 출력하세요.

def greet(name, lang="ko"):
    if lang == "ko":
        print(f"안녕, {name}")
    else:
        print(f"Hello, {name}")                 # "ko" 가 아니면 영어 인사

greet("민수")                                   # lang 을 안 주면 기본값 "ko"
greet("Tom", lang="en")                         # 이름=값 으로 lang 만 바꾸기
