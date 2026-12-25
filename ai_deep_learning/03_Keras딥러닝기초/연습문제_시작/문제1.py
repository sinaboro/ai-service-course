# 문제 1. ex04_mnist_dense.py의 숨은층을 Dense(256, relu) 와 Dense(128, relu) 두 개로 바꾸고, 3 에폭 학습 후 테스트 정확도와 전체 가중치 수(model.count_params())를 출력하세요.

import keras  # 딥러닝 도구 Keras
# TODO 1: ① keras.utils.set_random_seed(42) 로 난수를 고정하고 keras.datasets.mnist.load_data() 로 데이터를 불러와요
#         ② 픽셀 값을 255.0 으로 나눠 0 ~ 1 로 바꿔요 (학습용 · 테스트용 모두)
#         ③ keras.Sequential([...]) 에 층을 차례로 넣어요: Input(shape=(28, 28)) → Flatten → Dense(256, relu) → Dense(128, relu) → Dense(10, softmax)
#         ④ model.compile 로 optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"] 를 정해요
#         ⑤ model.fit 으로 3 에폭 학습해요 (epochs=3, batch_size=128)
#         ⑥ model.count_params() 로 가중치 수를, model.evaluate(테스트 데이터, 정답)[1] 로 테스트 정확도를 출력해요
#         ⑦ 정확도는 컴퓨터에 따라 조금 다를 수 있어요

# ▶ 이렇게 나오면 성공
#   가중치 수: 235146
#   테스트 정확도: 0.9769
