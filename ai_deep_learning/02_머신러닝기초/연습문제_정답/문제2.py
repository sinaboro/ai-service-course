# 문제 2. load_digits 데이터를 KNeighborsClassifier로 학습하고, 혼동 행렬에서 가장 많이 헷갈린 숫자 쌍을 찾아 출력하세요.

import numpy as np                            # 넘파이 (관례적으로 np 라는 별명)
from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split   # 학습용 / 테스트용 나누기
from sklearn.neighbors import KNeighborsClassifier   # 가까운 이웃 분류기
d = load_digits()                               # 8×8 손글씨 숫자 1797장
X_train, X_test, y_train, y_test = train_test_split(d.data, d.target, test_size=0.25, random_state=0)
pred = KNeighborsClassifier().fit(X_train, y_train).predict(X_test)   # 학습 → 테스트 예측
cm = confusion_matrix(y_test, pred)             # [정답, 예측] 별 개수 표
np.fill_diagonal(cm, 0)                       # 맞힌 칸(대각선)은 지우기
i, j = np.unravel_index(cm.argmax(), cm.shape)   # 가장 큰 칸의 (행, 열) 찾기
print(f"정답 {i} 을(를) {j} (으)로 {cm[i, j]}번 헷갈림")   # 행 = 정답, 열 = 예측
print("전체 정확도:", round((pred == y_test).mean(), 3))   # 맞힌 비율
