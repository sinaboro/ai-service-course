# 문제 1. ex01_first_model.py에서 n_neighbors를 1, 3, 5, 15, 50 으로 바꿔 테스트 정확도를 출력하세요.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
# TODO 1: 붓꽃 데이터 (꽃 150송이)
#         k = 가까운 이웃 몇 개를 볼지
#         score = 테스트 정확도

# ▶ 이렇게 나오면 성공
#   k= 1  정확도 0.967
#   k= 3  정확도 1.000
#   k= 5  정확도 1.000
#   k=15  정확도 0.967
#   k=50  정확도 0.900
