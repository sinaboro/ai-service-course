# 문제 2. load_digits 데이터를 KNeighborsClassifier로 학습하고, 혼동 행렬에서 가장 많이 헷갈린 숫자 쌍을 찾아 출력하세요.

import numpy as np                            # 넘파이 (관례적으로 np 라는 별명)
from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split   # 학습용 / 테스트용 나누기
from sklearn.neighbors import KNeighborsClassifier   # 가까운 이웃 분류기
# TODO 1: ① load_digits() 로 손글씨 숫자 데이터를 불러와 train_test_split 으로 나눠요 (아래 결과와 같게 하려면 test_size=0.25, random_state=0)
#         ② KNeighborsClassifier() 를 .fit() 으로 학습하고 .predict() 로 테스트 데이터를 예측해요
#         ③ confusion_matrix(정답, 예측) 으로 혼동 행렬 cm 을 만들어요 (행 = 정답, 열 = 예측)
#         ④ np.fill_diagonal(cm, 0) 으로 맞힌 칸(대각선)을 0 으로 지워 틀린 칸만 남겨요
#         ⑤ np.unravel_index(cm.argmax(), cm.shape) 로 가장 큰 칸의 (행, 열) 을 찾아 "정답 · 예측 · 횟수" 를 출력해요
#         ⑥ 예측이 정답과 같은 비율(비교한 뒤 .mean())을 소수 3자리로 출력해요

# ▶ 이렇게 나오면 성공
#   정답 1 을(를) 5 (으)로 1번 헷갈림
#   전체 정확도: 0.98
