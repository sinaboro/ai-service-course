# Python 기초

프로그래밍을 처음 배우는 사람을 위한 파이썬 기초. 출력과 변수부터 함수, 클래스, 파일·모듈, 클래스 타입 체크까지.

📕 **통합 교안 (PDF 한 권)**: [Python_기초_통합교안.pdf](Python_%EA%B8%B0%EC%B4%88_%ED%86%B5%ED%95%A9%EA%B5%90%EC%95%88.pdf) (122쪽) — 11개 장을 한 권으로 묶고, 장마다 개념 그림 · 직접 해 보기 · 용어 사전 · 문법 요약 · 오류 해결 모음을 더했어요.

> 🧭 [저장소 처음으로](../README.md)

## 📚 목차

| 장 | 주제 | 예제 폴더 | 교안 (Word) | 핵심 키워드 | 혼자 풀기 |
|:---:|---|---|---|---|:---:|
| 01 | 파이썬 시작하기 — 출력 · 변수 · 입력 | [01_시작하기](01_%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/) | [📘 교안](01_%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/01_%ED%8C%8C%EC%9D%B4%EC%8D%AC_%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0_%EA%B5%90%EC%95%88.docx) | `print()` `sep` `end` `#` | [💡 힌트](01_%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 02 | 자료형과 연산자 | [02_자료형과_연산자](02_%EC%9E%90%EB%A3%8C%ED%98%95%EA%B3%BC_%EC%97%B0%EC%82%B0%EC%9E%90/) | [📘 교안](02_%EC%9E%90%EB%A3%8C%ED%98%95%EA%B3%BC_%EC%97%B0%EC%82%B0%EC%9E%90/02_%EC%9E%90%EB%A3%8C%ED%98%95%EA%B3%BC_%EC%97%B0%EC%82%B0%EC%9E%90_%EA%B5%90%EC%95%88.docx) | `int` `float` `str` `//` `%` `**` `and` `or` `not` | [💡 힌트](02_%EC%9E%90%EB%A3%8C%ED%98%95%EA%B3%BC_%EC%97%B0%EC%82%B0%EC%9E%90/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 03 | 문자열 다루기 | [03_문자열](03_%EB%AC%B8%EC%9E%90%EC%97%B4/) | [📘 교안](03_%EB%AC%B8%EC%9E%90%EC%97%B4/03_%EB%AC%B8%EC%9E%90%EC%97%B4_%EA%B5%90%EC%95%88.docx) | `+` `*` `len()` `s[0]` `s[1:4]` `upper` `replace` `split` | [💡 힌트](03_%EB%AC%B8%EC%9E%90%EC%97%B4/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 04 | 조건문 — if · elif · else | [04_조건문](04_%EC%A1%B0%EA%B1%B4%EB%AC%B8/) | [📘 교안](04_%EC%A1%B0%EA%B1%B4%EB%AC%B8/04_%EC%A1%B0%EA%B1%B4%EB%AC%B8_%EA%B5%90%EC%95%88.docx) | `if` `if-else` `if-elif-else` `and` `or` | [💡 힌트](04_%EC%A1%B0%EA%B1%B4%EB%AC%B8/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 05 | 반복문 — for · while | [05_반복문](05_%EB%B0%98%EB%B3%B5%EB%AC%B8/) | [📘 교안](05_%EB%B0%98%EB%B3%B5%EB%AC%B8/05_%EB%B0%98%EB%B3%B5%EB%AC%B8_%EA%B5%90%EC%95%88.docx) | `for` `range()` `for` `while` | [💡 힌트](05_%EB%B0%98%EB%B3%B5%EB%AC%B8/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 06 | 리스트와 튜플 | [06_리스트와_튜플](06_%EB%A6%AC%EC%8A%A4%ED%8A%B8%EC%99%80_%ED%8A%9C%ED%94%8C/) | [📘 교안](06_%EB%A6%AC%EC%8A%A4%ED%8A%B8%EC%99%80_%ED%8A%9C%ED%94%8C/06_%EB%A6%AC%EC%8A%A4%ED%8A%B8%EC%99%80_%ED%8A%9C%ED%94%8C_%EA%B5%90%EC%95%88.docx) | `append` `insert` `remove` `for` | [💡 힌트](06_%EB%A6%AC%EC%8A%A4%ED%8A%B8%EC%99%80_%ED%8A%9C%ED%94%8C/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 07 | 딕셔너리와 집합 | [07_딕셔너리와_집합](07_%EB%94%95%EC%85%94%EB%84%88%EB%A6%AC%EC%99%80_%EC%A7%91%ED%95%A9/) | [📘 교안](07_%EB%94%95%EC%85%94%EB%84%88%EB%A6%AC%EC%99%80_%EC%A7%91%ED%95%A9/07_%EB%94%95%EC%85%94%EB%84%88%EB%A6%AC%EC%99%80_%EC%A7%91%ED%95%A9_%EA%B5%90%EC%95%88.docx) | `keys()` `values()` `items()` `get()` | [💡 힌트](07_%EB%94%95%EC%85%94%EB%84%88%EB%A6%AC%EC%99%80_%EC%A7%91%ED%95%A9/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 08 | 함수 | [08_함수](08_%ED%95%A8%EC%88%98/) | [📘 교안](08_%ED%95%A8%EC%88%98/08_%ED%95%A8%EC%88%98_%EA%B5%90%EC%95%88.docx) | `def` `return` | [💡 힌트](08_%ED%95%A8%EC%88%98/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 09 | 클래스와 객체 | [09_클래스와_객체](09_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%EA%B0%9D%EC%B2%B4/) | [📘 교안](09_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%EA%B0%9D%EC%B2%B4/09_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%EA%B0%9D%EC%B2%B4_%EA%B5%90%EC%95%88.docx) | `__init__` `self` | [💡 힌트](09_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%EA%B0%9D%EC%B2%B4/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 10 | 예외처리 · 파일 · 모듈 | [10_예외처리_파일_모듈](10_%EC%98%88%EC%99%B8%EC%B2%98%EB%A6%AC_%ED%8C%8C%EC%9D%BC_%EB%AA%A8%EB%93%88/) | [📘 교안](10_%EC%98%88%EC%99%B8%EC%B2%98%EB%A6%AC_%ED%8C%8C%EC%9D%BC_%EB%AA%A8%EB%93%88/10_%EC%98%88%EC%99%B8%EC%B2%98%EB%A6%AC_%ED%8C%8C%EC%9D%BC_%EB%AA%A8%EB%93%88_%EA%B5%90%EC%95%88.docx) | `try-except-else-finally` `with open()` | [💡 힌트](10_%EC%98%88%EC%99%B8%EC%B2%98%EB%A6%AC_%ED%8C%8C%EC%9D%BC_%EB%AA%A8%EB%93%88/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |
| 11 | 클래스와 타입 체크 | [11_클래스와_타입체크](11_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%ED%83%80%EC%9E%85%EC%B2%B4%ED%81%AC/) | [📘 교안](11_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%ED%83%80%EC%9E%85%EC%B2%B4%ED%81%AC/11_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%ED%83%80%EC%9E%85%EC%B2%B4%ED%81%AC_%EA%B5%90%EC%95%88.docx) | `type()` `isinstance()` `isinstance()` `issubclass()` `name: str` `-> int` | [💡 힌트](11_%ED%81%B4%EB%9E%98%EC%8A%A4%EC%99%80_%ED%83%80%EC%9E%85%EC%B2%B4%ED%81%AC/%EC%97%B0%EC%8A%B5%EB%AC%B8%EC%A0%9C_%ED%9E%8C%ED%8A%B8.md) |

## 📂 각 장 폴더 구성

```
01_시작하기/
├── NN_..._교안.docx     ← 학생용 Word 교안 (개념 설명 + 예제 해설 + 연습문제)
├── ex01_....py         ← 예제 코드 (교안에서 한 줄씩 설명)
├── ex02_....py
├── 연습문제_힌트.md     ← 💡 혼자 풀 때 먼저 여기부터: 문제 · 힌트 2단계 · 성공 출력
├── 연습문제_시작/       ← 빈칸(TODO) 시작 파일 — 여기에 직접 써요
└── 연습문제_정답/       ← 다 푼 뒤 비교하는 정답
    ├── 문제1.py
    └── ...
```

## 📝 장별 학습 목표

### 01. 파이썬 시작하기 — 출력 · 변수 · 입력

파이썬을 설치하고, 화면에 출력하고, 값을 저장하고, 입력을 받아 봅니다

- 파이썬 프로그램을 작성하고 실행할 수 있어요.
- `print()`로 글자와 숫자를 출력하고, `sep`, `end`로 모양을 바꿀 수 있어요.
- `#` 주석을 쓸 수 있어요.
- 변수를 만들고 값을 바꿀 수 있어요.
- `input()`으로 키보드 입력을 받을 수 있어요.

예제: `ex01_hello.py`, `ex02_print.py`, `ex03_variable.py`, `ex04_input.py`

### 02. 자료형과 연산자

숫자·문자·참거짓을 구분하고, 계산하고, 서로 바꿔 봅니다

- `int`, `float`, `str`, `bool` 자료형을 구분하고 `type()`으로 확인할 수 있어요.
- 사칙연산과 `//`(몫), `%`(나머지), `**`(거듭제곱)을 쓸 수 있어요.
- 비교 연산자와 `and`, `or`, `not`의 결과를 예측할 수 있어요.
- `int()`, `float()`, `str()`로 자료형을 바꿀 수 있어요.

예제: `ex01_types.py`, `ex02_arithmetic.py`, `ex03_compare_logic.py`, `ex04_convert.py`

### 03. 문자열 다루기

글자를 자르고, 찾고, 바꾸고, 보기 좋게 출력합니다

- 문자열을 만들고 `+`, `*`, `len()`을 쓸 수 있어요.
- 인덱싱(`s[0]`)과 슬라이싱(`s[1:4]`)으로 원하는 부분을 꺼낼 수 있어요.
- `upper`, `replace`, `split`, `strip`, `find` 등 문자열 메서드를 쓸 수 있어요.
- f-string으로 변수를 넣어 보기 좋게 출력할 수 있어요.

예제: `ex01_string_basic.py`, `ex02_index_slice.py`, `ex03_methods.py`, `ex04_fstring.py`

### 04. 조건문 — if · elif · else

상황에 따라 다른 코드를 실행합니다. 들여쓰기가 처음 등장해요!

- `if`, `if-else`, `if-elif-else`를 쓸 수 있어요.
- 파이썬의 **들여쓰기** 규칙을 알아요.
- `and`, `or`로 여러 조건을 합칠 수 있어요.
- 조건부 표현식(`A if 조건 else B`)을 쓸 수 있어요.

예제: `ex01_if.py`, `ex02_if_else.py`, `ex03_elif_grade.py`, `ex04_bus_fee.py`

### 05. 반복문 — for · while

같은 일을 여러 번, 컴퓨터에게 맡깁니다

- `for`와 `range()`로 정해진 횟수만큼 반복할 수 있어요.
- `for`로 문자열·리스트의 값을 하나씩 꺼낼 수 있어요.
- `while`로 조건이 참인 동안 반복할 수 있어요.
- `break`, `continue`로 반복의 흐름을 바꿀 수 있어요.
- 중첩 반복문으로 구구단을 출력할 수 있어요.

예제: `ex01_for_range.py`, `ex02_for_sum.py`, `ex03_while.py`, `ex04_break_continue.py`, `ex05_nested.py`

### 06. 리스트와 튜플

여러 값을 순서대로 한 곳에 담아 관리합니다

- 리스트를 만들고 인덱싱·슬라이싱으로 값을 꺼낼 수 있어요.
- `append`, `insert`, `remove`, `pop`, `sort`로 리스트를 바꿀 수 있어요.
- `for`로 리스트를 돌며 합계·최댓값을 구할 수 있어요.
- 리스트 컴프리헨션으로 새 리스트를 한 줄에 만들 수 있어요.
- 튜플이 리스트와 무엇이 다른지 알아요.

예제: `ex01_list_basic.py`, `ex02_list_methods.py`, `ex03_list_loop.py`, `ex04_comprehension.py`, `ex05_tuple.py`

### 07. 딕셔너리와 집합

이름표(키)로 값을 찾고, 중복 없는 모음을 다룹니다

- 딕셔너리를 만들고 키로 값을 읽고·추가하고·바꾸고·삭제할 수 있어요.
- `keys()`, `values()`, `items()`로 딕셔너리를 반복할 수 있어요.
- `get()`으로 없는 키를 안전하게 다룰 수 있어요.
- 딕셔너리로 개수 세기를 할 수 있어요.
- 집합(set)으로 중복을 없애고 교집합·합집합을 구할 수 있어요.

예제: `ex01_dict_basic.py`, `ex02_dict_loop.py`, `ex03_dict_count.py`, `ex04_set.py`

### 08. 함수

반복되는 코드에 이름을 붙여 묶고, 필요할 때 불러 씁니다

- `def`로 함수를 만들고 호출할 수 있어요.
- 매개변수와 `return`으로 값을 주고받을 수 있어요.
- 기본값 매개변수와 키워드 인자를 쓸 수 있어요.
- 지역 변수와 전역 변수의 차이를 알아요.
- `lambda`로 짧은 함수를 만들어 `sorted`, `map`, `filter`에 쓸 수 있어요.

예제: `ex01_def.py`, `ex02_params_return.py`, `ex03_default_keyword.py`, `ex04_scope.py`, `ex05_lambda.py`

### 09. 클래스와 객체

데이터와 기능을 하나의 "설계도"로 묶습니다

- 클래스와 객체(인스턴스)의 차이를 설명할 수 있어요.
- `__init__`과 `self`의 역할을 알아요.
- 메서드를 만들어 객체의 데이터를 다룰 수 있어요.
- `__str__`로 객체 출력 모양을 정할 수 있어요.
- 상속과 메서드 오버라이딩을 쓸 수 있어요.

예제: `ex01_class_basic.py`, `ex02_init_self.py`, `ex03_account.py`, `ex04_inheritance.py`

### 10. 예외처리 · 파일 · 모듈

오류에 대비하고, 파일에 저장하고, 남이 만든 도구를 가져다 씁니다

- `try-except-else-finally`로 오류에 대비할 수 있어요.
- `with open()`으로 텍스트 파일을 쓰고 읽을 수 있어요.
- CSV 파일을 직접 읽어 계산할 수 있어요.
- `import`로 모듈을 가져다 쓰고, 직접 모듈을 만들 수 있어요.
- `pip`로 외부 패키지(NumPy, pandas)를 설치하는 법을 알아요.

예제: `ex01_try_except.py`, `ex02_file_write_read.py`, `ex03_csv_file.py`, `mytools.py`, `ex04_module.py`

### 11. 클래스와 타입 체크

값의 자료형을 확인하고, 잘못된 값이 객체에 들어오지 못하게 막습니다

- `type()`과 `isinstance()`의 차이를 설명하고 골라 쓸 수 있어요.
- 상속 관계에서 `isinstance()`, `issubclass()`가 어떻게 동작하는지 알아요.
- 타입 힌트(`name: str`, `-> int`)를 쓸 수 있고, 실행 중에는 검사되지 않는다는 것을 알아요.
- `__init__`에서 자료형을 검사하고 `TypeError`, `ValueError`를 발생시킬 수 있어요.
- `@property`와 setter로 속성을 바꿀 때마다 자료형을 검사할 수 있어요.
- `dataclass`와 `__post_init__`으로 짧고 안전한 클래스를 만들 수 있어요.
- `Optional`, `X | None`, `list[int]` 같은 힌트를 쓰고, 리스트 원소까지 검사할 수 있어요.
- 덕 타이핑의 개념을 알고, mypy로 실행 전에 타입 오류를 찾을 수 있어요.

예제: `ex01_type_isinstance.py`, `ex02_inheritance_check.py`, `ex03_type_hints.py`, `ex04_init_validation.py`, `ex05_property_setter.py`, `ex06_readonly_property.py`, `ex07_dataclass.py`, `ex08_optional_union_list.py`, `ex09_duck_typing.py`, `ex10_mypy_check.py`, `ex11_project_inventory.py`

## 🎬 함께 보면 좋은 유튜브 무료 파이썬 강좌

교안으로 공부한 뒤 복습용으로, 또는 예습용으로 보면 좋은 무료 강의입니다.

| # | 강좌 | 채널 | 형식 | 추천 대상 |
|:---:|---|---|---|---|
| 1 | [파이썬 코딩 무료 강의 (기본편) - 6시간 뒤면 여러분도 개발자가 될 수 있어요](https://www.youtube.com/watch?v=kWiCuklohdY) | 나도코딩 | 영상 1편 (약 6시간) | 처음 배우는 사람, 한 번에 쭉 보고 싶은 사람 |
| 2 | [최신 파이썬 코딩 무료 강의 - 2024 점프 투 파이썬 통합본](https://www.youtube.com/watch?v=ftQZo7XaTOA) | 조코딩 JoCoding | 영상 1편 (통합본) | 『점프 투 파이썬』 교재와 함께 공부할 사람 |
| 3 | [[파이썬 기초 강의] 혼자 공부하는 파이썬(개정판)](https://www.youtube.com/playlist?list=PLVsNizTWUw7FvE4FSPmYTtqtwUe0je4r_) | 한빛미디어 | 재생목록 | 장별로 나눠서 차근차근 듣고 싶은 사람 |
| 4 | [파이썬 기초 무료 강의 - 한양대 ERICA 도경구 교수](https://www.youtube.com/watch?v=ns61Ol2OIuo) | 메타코드M | 영상 1편 | 대학 강의처럼 개념을 깊이 이해하고 싶은 사람 |
| 5 | [파이썬(python) 기초강의](https://www.youtube.com/playlist?list=PL5bK87xH5V1yNr-2G9nMjBNlGp0_bduIr) | 프로그래머 김플 스튜디오 | 재생목록 | 설치부터 짧은 영상으로 따라 하고 싶은 사람 |

> 💡 영상만 보지 말고, 이 저장소의 예제 코드를 **직접 타이핑하며** 따라 해 보세요. 백견불여일타!

## ▶ 실행 방법

```bash
cd python/01_시작하기
python ex01_hello.py
```

> 각 장 폴더로 이동(`cd`)한 뒤 실행하세요. 파일을 읽고 쓰는 예제는 실행한 폴더 또는 예제 파일 위치를 기준으로 동작해요.

➡ 다음 과정: [NumPy 기초](../numpy/README.md)
