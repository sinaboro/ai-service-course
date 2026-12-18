# 문제 1. ex04_mnist_dense.py의 숨은층을 Dense(256, relu) 와 Dense(128, relu) 두 개로 바꾸고, 3 에폭 학습 후 테스트 정확도와 전체 가중치 수(model.count_params())를 출력하세요.

import keras  # 딥러닝 도구 Keras
keras.utils.set_random_seed(42)
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0   # 0 ~ 255 → 0 ~ 1
model = keras.Sequential([                      # 층을 차례로 쌓는 모델
    keras.Input(shape=(28, 28)), keras.layers.Flatten(),   # 28×28 그림 → 784칸 한 줄로
    keras.layers.Dense(256, activation="relu"),   # 숨은층 ① 256개
    keras.layers.Dense(128, activation="relu"),   # 숨은층 ② 128개
    keras.layers.Dense(10, activation="softmax"),   # 출력층: 숫자 10개 확률
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(x_train, y_train, epochs=3, batch_size=128, verbose=0)
print("가중치 수:", model.count_params())       # 층마다 가중치 + 편향을 모두 센 수
print("테스트 정확도:", round(model.evaluate(x_test, y_test, verbose=0)[1], 4))
