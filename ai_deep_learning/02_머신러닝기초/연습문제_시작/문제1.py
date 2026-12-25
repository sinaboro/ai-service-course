# 문제 1. ex01_first_model.py에서 n_neighbors를 1, 3, 5, 15, 50 으로 바꿔 테스트 정확도를 출력하세요.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
# TODO 1: ① load_iris() 로 붓꽃 데이터를 불러와요
#         ② train_test_split 으로 학습용과 테스트용을 나눠요 (아래 결과와 같게 하려면 test_size=0.2, random_state=42, stratify=정답)
#         ③ for 로 k 를 1, 3, 5, 15, 50 으로 바꿔요 (k = 가까운 이웃을 몇 개 볼지)
#         ④ 반복 안에서 KNeighborsClassifier(n_neighbors=k) 를 만들어 .fit() 으로 학습해요
#         ⑤ .score(테스트 데이터, 테스트 정답) 으로 정확도를 구해 k 와 함께 출력해요 (k 는 {k:2d}, 정확도는 :.3f)

# ▶ 이렇게 나오면 성공
#   k= 1  정확도 0.967
#   k= 3  정확도 1.000
#   k= 5  정확도 1.000
#   k=15  정확도 0.967
#   k=50  정확도 0.900
