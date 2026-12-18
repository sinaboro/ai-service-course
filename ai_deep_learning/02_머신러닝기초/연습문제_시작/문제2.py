# 문제 2. load_digits 데이터를 KNeighborsClassifier로 학습하고, 혼동 행렬에서 가장 많이 헷갈린 숫자 쌍을 찾아 출력하세요.

import numpy as np                            # 넘파이 (관례적으로 np 라는 별명)
from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split   # 학습용 / 테스트용 나누기
from sklearn.neighbors import KNeighborsClassifier   # 가까운 이웃 분류기
# TODO 1: 8×8 손글씨 숫자 1797장
#         학습 → 테스트 예측
#         [정답, 예측] 별 개수 표
#         맞힌 칸(대각선)은 지우기
#         가장 큰 칸의 (행, 열) 찾기
#         행 = 정답, 열 = 예측
#         맞힌 비율

# ▶ 이렇게 나오면 성공
#   정답 1 을(를) 5 (으)로 1번 헷갈림
#   전체 정확도: 0.98
